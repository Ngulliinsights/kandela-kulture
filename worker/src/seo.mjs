'use strict';
// SEO helpers for the Worker: single origin resolution, canonical URLs, sitemap.xml, robots.txt.
import SITEMAP_ROUTES from '../../data/sitemap.json' with { type: 'json' };

export { SITEMAP_ROUTES };

export const resolveOrigin = (env, url) =>
  String((env && env.SITE_ORIGIN) || (url && url.origin) || '').replace(/\/+$/, '');

export function canonicalPath(pathname) {
  let p = String(pathname || '/').replace(/\.html$/i, '');
  if (!p || p === '/index') return '/';
  if (p.length > 1 && p.endsWith('/')) p = p.slice(0, -1);
  return p;
}

const escXml = s => String(s)
  .replace(/&/g, '&amp;')
  .replace(/</g, '&lt;')
  .replace(/>/g, '&gt;')
  .replace(/"/g, '&quot;')
  .replace(/'/g, '&apos;');

export function renderSitemap(origin) {
  const base = String(origin || '').replace(/\/+$/, '');
  const urls = SITEMAP_ROUTES.map(r => {
    const cf = r.changefreq ? `<changefreq>${r.changefreq}</changefreq>` : '';
    return `<url><loc>${escXml(base + r.path)}</loc>${cf}</url>`;
  }).join('');
  return `<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">${urls}</urlset>\n`;
}

export function renderRobots(origin) {
  const base = String(origin || '').replace(/\/+$/, '');
  return `User-agent: *\nAllow: /\nDisallow: /api/\nSitemap: ${base}/sitemap.xml\n`;
}
