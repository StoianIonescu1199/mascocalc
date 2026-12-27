package app.surco;

import android.app.Notification;
import android.app.NotificationChannel;
import android.app.NotificationManager;
import android.app.PendingIntent;
import android.app.Service;
import android.content.Context;
import android.content.Intent;
import android.media.MediaMetadata;
import android.media.session.MediaSession;
import android.media.session.PlaybackState;
import android.os.Handler;
import android.os.IBinder;
import android.os.Looper;

/** Mantiene la música sonando con la pantalla apagada y muestra los controles en la notificación. */
public class PlayService extends Service {
    private static final String CHANNEL = "music";
    private static final long IDLE = 10 * 60 * 1000;
    private static PlayService running;
    private static String title = "Surco", artist = "";
    private static boolean playing;

    private final Handler handler = new Handler(Looper.getMainLooper());
    private final Runnable idle = new Runnable() {
        @Override public void run() { stopSelf(); }
    };
    private MediaSession session;

    static void update(Context c, String newTitle, String newArtist, boolean isPlaying) {
        title = newTitle;
        artist = newArtist;
        playing = isPlaying;
        if (running != null) running.show();
        else if (isPlaying) try {
            c.startForegroundService(new Intent(c, PlayService.class));
        } catch (IllegalStateException e) { /* Android no deja iniciarlo desde segundo plano */ }
    }

    private static void send(String command) {
        if (MainActivity.current != null) MainActivity.current.command(command);
    }

    @Override
    public void onCreate() {
        super.onCreate();
        running = this;
        NotificationChannel ch = new NotificationChannel(CHANNEL, "Reproducción", NotificationManager.IMPORTANCE_LOW);
        ch.setShowBadge(false);
        getSystemService(NotificationManager.class).createNotificationChannel(ch);
        session = new MediaSession(this, "Surco");
        session.setCallback(new MediaSession.Callback() {
            @Override public void onPlay() { send("play"); }
            @Override public void onPause() { send("pause"); }
            @Override public void onSkipToNext() { send("next"); }
            @Override public void onSkipToPrevious() { send("prev"); }
        });
        session.setActive(true);
    }

    @Override
    public int onStartCommand(Intent i, int flags, int id) {
        String action = i == null ? null : i.getAction();
        show();
        if (action != null) send(action);
        return START_NOT_STICKY;
    }

    private Notification.Action button(int icon, String label, String command) {
        PendingIntent p = PendingIntent.getService(this, 0, new Intent(this, PlayService.class).setAction(command), PendingIntent.FLAG_IMMUTABLE);
        return new Notification.Action.Builder(android.graphics.drawable.Icon.createWithResource(this, icon), label, p).build();
    }

    private void show() {
        session.setMetadata(new MediaMetadata.Builder().putString(MediaMetadata.METADATA_KEY_TITLE, title).putString(MediaMetadata.METADATA_KEY_ARTIST, artist).build());
        session.setPlaybackState(new PlaybackState.Builder()
            .setActions(PlaybackState.ACTION_PLAY | PlaybackState.ACTION_PAUSE | PlaybackState.ACTION_PLAY_PAUSE | PlaybackState.ACTION_SKIP_TO_NEXT | PlaybackState.ACTION_SKIP_TO_PREVIOUS)
            .setState(playing ? PlaybackState.STATE_PLAYING : PlaybackState.STATE_PAUSED, PlaybackState.PLAYBACK_POSITION_UNKNOWN, 1).build());
        PendingIntent open = PendingIntent.getActivity(this, 0, new Intent(this, MainActivity.class), PendingIntent.FLAG_IMMUTABLE);
        startForeground(1, new Notification.Builder(this, CHANNEL)
            .setSmallIcon(R.drawable.note).setContentTitle(title).setContentText(artist).setContentIntent(open)
            .setVisibility(Notification.VISIBILITY_PUBLIC).setOngoing(playing)
            .addAction(button(android.R.drawable.ic_media_previous, "Anterior", "prev"))
            .addAction(playing ? button(android.R.drawable.ic_media_pause, "Pausar", "pause") : button(android.R.drawable.ic_media_play, "Reproducir", "play"))
            .addAction(button(android.R.drawable.ic_media_next, "Siguiente", "next"))
            .setStyle(new Notification.MediaStyle().setMediaSession(session.getSessionToken()).setShowActionsInCompactView(0, 1, 2)).build());
        handler.removeCallbacks(idle);
        if (!playing) handler.postDelayed(idle, IDLE);
    }

    @Override
    public void onDestroy() {
        running = null;
        handler.removeCallbacks(idle);
        session.release();
        super.onDestroy();
    }

    @Override
    public IBinder onBind(Intent i) { return null; }
}
