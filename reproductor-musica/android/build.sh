#!/bin/sh
# Compila Surco.apk sin Android Studio (Debian/Ubuntu):
#   apt install aapt apksigner zipalign dalvik-exchange default-jdk-headless zip
# Uso: ANDROID_JAR=android.jar KEYSTORE=clave.jks KEYPASS=contraseña android/build.sh salida.apk
# Usa siempre la misma clave: Android solo actualiza una app si la firma coincide. No la subas al repositorio.
set -eu
: "${ANDROID_JAR:?}" "${KEYSTORE:?}" "${KEYPASS:?}"
export KEYPASS
OUT=$(realpath -m "$1"); HERE=$(cd "$(dirname "$0")" && pwd); WEB=$(dirname "$HERE"); T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
mkdir -p "$T/assets/www" "$T/gen" "$T/classes"
cp -r "$WEB/index.html" "$WEB/style.css" "$WEB/js" "$WEB/fonts" "$WEB/icon.svg" "$WEB/icon-192.png" "$WEB/icon-512.png" "$WEB/manifest.webmanifest" "$WEB/LICENSE" "$T/assets/www/"
aapt package -f -m -J "$T/gen" -M "$HERE/AndroidManifest.xml" -S "$HERE/res" -A "$T/assets" -I "$ANDROID_JAR" -F "$T/app.apk"
javac -nowarn -encoding UTF-8 --release 8 -classpath "$ANDROID_JAR" -d "$T/classes" $(find "$HERE/src" "$T/gen" -name '*.java')
dalvik-exchange --dex --min-sdk-version=29 --output="$T/classes.dex" "$T/classes"
(cd "$T" && zip -q app.apk classes.dex)
zipalign -f 4 "$T/app.apk" "$T/aligned.apk"
[ -f "$KEYSTORE" ] || keytool -genkeypair -keystore "$KEYSTORE" -storepass:env KEYPASS -alias surco -keyalg RSA -keysize 3072 -validity 10000 -dname CN=Surco
apksigner sign --ks "$KEYSTORE" --ks-pass env:KEYPASS --out "$OUT" "$T/aligned.apk"
