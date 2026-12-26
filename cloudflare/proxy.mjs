export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const publicOrigin = url.origin;
    const upstream = new URL(env.ORIGIN);
    if (url.protocol !== "https:") {
      url.protocol = "https:";
      return Response.redirect(url.href, 308);
    }
    const origin = request.headers.get("Origin");
    if (origin && origin !== publicOrigin && origin !== "https://quiz-app-frontend.nick-efe-oni.dev" && !["GET", "HEAD"].includes(request.method)) {
      return new Response("Invalid origin", {status: 403});
    }
    url.host = upstream.host;
    const headers = new Headers(request.headers);
    for (const key of ["host", "forwarded", "x-forwarded-host", "x-forwarded-port", "x-forwarded-proto"]) {
      headers.delete(key);
    }
    if (origin === publicOrigin) headers.set("Origin", upstream.origin);
    const res = await fetch(url, {
      method: request.method, headers, body: request.body, redirect: "manual"
    });
    const response = new Response(res.body, res);
    const location = res.headers.get("Location");
    if (location) {
      const dest = new URL(location, upstream);
      if (dest.origin === upstream.origin) {
        response.headers.set("Location", publicOrigin + dest.pathname + dest.search + dest.hash);
      }
    }
    response.headers.set("Cache-Control", "private, no-store");
    return response;
  }
};
