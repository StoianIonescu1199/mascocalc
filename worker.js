// Sirve el archivo de verificación de Google sin redirección (Cloudflare quitaría el ".html").
// Todo lo demás lo sirven los archivos estáticos de dist/.
const GOOGLE = "/google73e8da118a888719.html";
export default {
  async fetch(request, env) {
    if (new URL(request.url).pathname === GOOGLE) {
      return new Response("google-site-verification: google73e8da118a888719.html",
        { headers: { "content-type": "text/html; charset=utf-8" } });
    }
    return env.ASSETS.fetch(request);
  },
};
