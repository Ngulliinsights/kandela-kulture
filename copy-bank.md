# Canonical Copy Bank (Shared Across Two or More Files)

Any sentence listed here appears identically in two or more files. Update every listed file together and run `node --test tests/continuity.test.js` to confirm zero drift.

## Audience Labels (C8)

- **Open default:** `Open to everyone 18 and over`
  - `data/events.json` (`build-day.audienceLabel`)
  - `public/gatherings.html`
  - `public/g-build-day.html`
  - `worker/src/app.mjs` (`/api/events` default fallback)
  - `server/app.js` (`/api/events` default fallback)
  - `public/assets/js/app.js` (`EV_AUD` fallback / default)
- **Mixed ages:** `Built so ages can mix` *(TODO(owner): OWNER-2)*
  - `data/events.json` (`supper-walk.audienceLabel`)
  - `public/gatherings.html`
  - `public/g-supper-walk.html`
  - `public/assets/js/app.js` (`EV_AUD['supper-walk']`)
- **Stage of life (peers):** `Shaped for a stage of life` *(TODO(owner): OWNER-2)*
  - `public/gatherings.html` (filter chip)

## Gatherings Age & Format Microcopy (C8)

- **Under the gatherings list:** `Every gathering is for people 18 and over. Some are built so that ages can mix, and some are shaped for a similar stage of life. Each event says who it suits.` *(TODO(owner): OWNER-2)*
  - `public/gatherings.html`
- **FAQ age & audience answer (C7 companion):** `Every gathering is for people 18 and over. Some are built so that different ages can meet, and some are shaped for people at a similar stage of life. Each event says who it suits, and you are never asked how old you are.` *(TODO(owner): OWNER-2)*
  - `public/faq.html`

## Host Conduct Lines (C9) *(TODO(owner): OWNER-1, OWNER-4)*

Shared identically between `public/keeper.html` and `public/lamplighters.html`:

1. `Welcome people at the door, not on the floor.`
2. `Invite once, and accept the first no.`
3. `If someone looks uncomfortable, change the subject or the seat, and tell the Keeper.`
4. `Ask before taking a photo, and respect the answer.`
5. `Never ask for contact details in someone's moment of release. Offer how to opt in, and let them come to you.`
6. `Name a person guests can speak to, and make sure they know who it is.`

## Partner Floor Boundary Promise (C10) *(TODO(owner): OWNER-1, OWNER-6)*

Shared identically across `public/studios.html`, `public/spaces.html`, and `public/partners.html`:

- `We don't work your floor. We run a separate gathering that your dancers can choose to come to, or not.`
