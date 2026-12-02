# Kandela Kulture: website and RSVP backend

A multipage static site (29 pages) plus a small, dependency-free Node backend. Node 20 or later. No `npm install` needed.

```
public/      the website (static HTML, CSS, JS, fonts, patterns, logo sprite, service worker)
server/      app.js (API and static server), store.js (JSONL storage), start.js
data/        events.json (edit this to add gatherings), *.jsonl (created at runtime; never commit)
scripts/     purge.js (daily retention clean-up)
tests/       backend and site tests (node:test)
```

## Run

```
cp .env.example .env      # then export the values, or set them in your host
ADMIN_TOKEN=your-long-random-token npm start     # http://localhost:3000
npm test                  # 33 tests
```

## Deploy to Cloudflare Workers (free tier)

The site runs on Workers Static Assets plus a Worker (`worker/`) that mirrors every `/api/*` route. Storage is D1 (SQLite); the daily retention purge runs on a Cron Trigger. The Node server above remains for local development and tests — production is the Worker.

One-time setup:

```
npm i -D wrangler
npx wrangler login
npx wrangler d1 create kandela-kulture     # paste database_id into wrangler.toml
npx wrangler secret put ADMIN_TOKEN        # repeat for HASH_SALT and any WA_*/RESEND_API_KEY secrets
npm run deploy
```

Then point your domain at the Worker (Workers → kandela-kulture → Settings → Domains & Routes). Set `SITE_ORIGIN` and `MAIL_FROM` in `wrangler.toml [vars]` to your real values. `RESEND_API_KEY` (secret) enables admin email alerts; without it, alerts are skipped exactly as when SMTP is unset on Node.

Local Worker dev (uses local D1 via `--local`, no deploy needed): `npm run dev:worker`, then open http://localhost:8787.

## The experimental layer (assets/js/creative.js)

Progressive enhancement: the site works without it, and it respects reduced motion.

- **Living hero:** a field of flames with a drifting river of light; move or touch to ignite, and the light spreads.
- **Igniting headlines:** words light up one by one (whole words, so kerning is untouched). The full text stays in `aria-label`.
- **The wick:** a flame that travels down the page as you scroll (wide screens).
- **Constellation menu:** the sitemap as a network of Hearths. The accessible list stays underneath.
- **The Lighting room:** click one light and it spreads. Sound is off until asked; each light plays a pentatonic note.
- **Reading light:** manifesto words brighten as they reach the middle of the screen.
- **Passport:** tilts to touch, takes a stamp (Enter or Space works too).
- **Page transitions:** native cross-document view transitions where supported.

**Type and motion system** (`assets/css/style.css`): headings use Bricolage Grotesque with optical sizing, balanced wrapping and metric-matched fallbacks, so text does not jump when fonts load. Durations are tokens (`--t1` 140ms to `--t4` 760ms) with an expo-out easing (`--eo`). Content is never hidden without JavaScript. The menu opens as a circle of light from the button, with focus managed (Escape closes, focus returns). Page changes use native view transitions with a circular reveal from where you clicked (`assets/js/vt.js`, which must load before `app.js`).

To switch it all off, remove the `creative.js` script tag. Optional runtime check: `npm i jsdom --no-save && node tests/optional/dom-runtime.js`.

## Add or change gatherings

Edit `data/events.json` (id, title, date, time, area, bring, access, host, cap, line). `line` is the closing sentence on the event page (`public/g-<id>.html`); keep the two in sync when regenerating. Event pages and the gatherings list in `public/` are static, so ask the builder to regenerate them, or edit the HTML. The API reads `events.json` directly for capacity and dates.

## Endpoints

| Route | What it does |
| --- | --- |
| `POST /api/rsvp` | Saves a place. Validates a Kenyan number, requires 18+, records consent per purpose, ignores honeypot hits, refuses full or past events, idempotent per phone and event |
| `POST /api/stop` | Withdraws all consent for a number; never reveals whether it exists |
| `POST /api/enquiry` | Partner or collaborator enquiry |
| `POST /api/wa-click` | Anonymous counter for WhatsApp CTA clicks; feeds the API volume trigger |
| `GET`/`POST /api/wa/webhook` | Meta webhook for the WhatsApp Cloud API (`WA_MODE=api`, or `auto` past `WA_API_THRESHOLD` chats in 30 days). Verifies `X-Hub-Signature-256`, records RSVPs/STOP/REMIND/waitlist, replies via Graph API |
| `GET /api/admin/wa-status` | WhatsApp mode, volume counters and configuration state. Needs `Authorization: Bearer ADMIN_TOKEN` |
| `GET /api/events` | Gatherings with spots left |
| `GET /api/admin/summary`, `/rsvps.csv` | Aggregate counts and a CSV export (formula-safe). Needs `Authorization: Bearer ADMIN_TOKEN` |
| `GET` or `DELETE /api/admin/subject?phone=` | Subject access and erasure (leaves a hashed tombstone, no number) |
| `POST /api/admin/purge` | Retention purge (also prunes WhatsApp counters). `AUTO_PURGE=1` runs it daily in-process; `npm run purge` from cron prefers this endpoint so the store cache stays in sync |

## Data protection built in

Collect only first name, phone, optional needs. Consent is recorded per purpose with a timestamp and notice version, never pre-ticked. Data is deleted 90 days after a gathering unless the person opted in to future gatherings (their notes are still stripped). No cookies, no trackers, no third-party requests, strict CSP. The admin token is the only secret; keep `data/` outside any public path and back it up. Confirm registration, retention and wording with a Kenyan lawyer before launch.

## Before you go live

1. Replace the sample gatherings and every "Sample" label.
2. WhatsApp number lives in one place: `data-number` on the `assets/js/whatsapp.js` script tag in each page. `assets/js/whatsapp.js` wires all WhatsApp CTAs (page-aware prefilled messages), adds "Continue on WhatsApp instead" to the RSVP form, an office-hours note, and the `/api/wa-click` beacon that feeds the API volume trigger. Per-link overrides: `data-wa="off"`, `data-wa-text`, `data-wa-event`.
3. Set a real domain in `public/sitemap.xml` and `robots.txt`.
4. Put the app behind HTTPS (a reverse proxy or host). Set `TRUST_PROXY=1` only if it sets `X-Forwarded-For`.
5. Write the safeguarding policy, then replace the summary on `safety.html`.
6. Have a designer rebuild the logo and patterns as production masters.
