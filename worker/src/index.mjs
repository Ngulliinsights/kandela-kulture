'use strict';
// Cloudflare Worker entrypoint: /api/* routes, dynamic SEO metadata/sitemap/robots, static assets.
import { api, runPurge, SEC } from './app.mjs';
import { resolveOrigin, canonicalPath, renderSitemap, renderRobots } from './seo.mjs';

const escAttr = s => String(s).replace(/&/g, '&amp;').replace(/"/g, '&quot;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

function rewriteHead(res, origin, normPath) {
  const isSpecial = normPath === '/404' || normPath === '/offline';
  const canonicalUrl = `${origin}${normPath}`;
  let rw = new HTMLRewriter()
    .on('link[rel="canonical"]', { element(e) { e.remove(); } })
    .on('meta[property="og:url"]', { element(e) { e.remove(); } })
    .on('meta[property="og:image"]', {
      element(e) {
        const c = e.getAttribute('content') || '';
        if (c && !/^https?:\/\//i.test(c)) {
          e.setAttribute('content', `${origin}/${c.replace(/^\/+/, '')}`);
        }
      },
    });
  if (!isSpecial) {
    rw = rw.on('head', {
      element(e) {
        e.append(
          `<link rel="canonical" href="${escAttr(canonicalUrl)}"><meta property="og:url" content="${escAttr(canonicalUrl)}">`,
          { html: true },
        );
      },
    });
  }
  return rw.transform(res);
}

export default {
  async fetch(request, env, ctx) {
    const url = new URL(request.url);
    try {
      if (url.pathname.startsWith('/api/')) return await api(request, env, url, ctx);
      const origin = resolveOrigin(env, url);
      if (url.pathname === '/sitemap.xml') {
        return new Response(renderSitemap(origin), {
          status: 200,
          headers: { 'content-type': 'application/xml; charset=utf-8', 'cache-control': 'public, max-age=3600', ...SEC },
        });
      }
      if (url.pathname === '/robots.txt') {
        return new Response(renderRobots(origin), {
          status: 200,
          headers: { 'content-type': 'text/plain; charset=utf-8', 'cache-control': 'public, max-age=3600', ...SEC },
        });
      }
      const res = await env.ASSETS.fetch(request);
      const ct = res.headers.get('content-type') || '';
      const out = (res.status === 200 && ct.includes('text/html') && typeof HTMLRewriter === 'function')
        ? rewriteHead(res, origin, canonicalPath(url.pathname))
        : res;
      // Asset responses carry the platform's cache headers; re-wrap to add
      // the site's security headers uniformly.
      const headers = new Headers(out.headers);
      for (const [k, v] of Object.entries(SEC)) headers.set(k, v);
      return new Response(out.body, { status: out.status, statusText: out.statusText, headers });
    } catch (e) {
      console.error(e && e.message ? e.message : e);
      return new Response(JSON.stringify({ error: 'Something went wrong.' }), {
        status: 500,
        headers: { 'content-type': 'application/json', 'cache-control': 'no-store', ...SEC },
      });
    }
  },

  // Daily retention purge (wrangler.toml [triggers] crons).
  async scheduled(event, env, ctx) {
    ctx.waitUntil(runPurge(env)
      .then(r => console.log('purge', JSON.stringify(r)))
      .catch(e => console.error('purge failed:', e && e.message ? e.message : e)));
  },
};
