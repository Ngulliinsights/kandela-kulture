'use strict';
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');

const ROOT = path.join(__dirname, '..');
const PUB = path.join(ROOT, 'public');
const read = rel => fs.readFileSync(path.join(ROOT, rel), 'utf8');
const htmlFiles = fs.readdirSync(PUB).filter(f => f.endsWith('.html')).sort();
const jsFiles = fs.readdirSync(path.join(PUB, 'assets/js')).filter(f => f.endsWith('.js')).sort();
const stripComments = html => html.replace(/<!--[\s\S]*?-->/g, '');
const visibleText = html =>
  stripComments(html)
    .replace(/<(script|style)[^>]*>[\s\S]*?<\/\1>/gi, ' ')
    .replace(/<[^>]+>/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();

function validateEventSchema(ev) {
  assert.equal(typeof ev.id, 'string');
  assert.ok(ev.id.length > 0);
  assert.equal(typeof ev.title, 'string');
  assert.ok(ev.title.length > 0);
  assert.match(ev.date, /^\d{4}-\d{2}-\d{2}$/);
  assert.match(ev.time, /^\d{2}:\d{2}$/);
  if (ev.audience !== undefined) {
    assert.ok(['open', 'mixed', 'peers'].includes(ev.audience), 'valid audience enum');
  }
  const label = ev.audienceLabel ?? 'Open to everyone 18 and over';
  assert.equal(typeof label, 'string');
  assert.ok(label.length > 0);
  if (ev.ageBand !== undefined) {
    assert.equal(typeof ev.ageBand, 'string');
    assert.ok(ev.ageBand.length > 0);
  }
  return true;
}

const C_BLOCKS = [
  {
    file: 'public/about.html',
    strings: [
      'The dancefloor is a real place to let go. People bring heavy things in, move through them in a room full of strangers, and walk out alone. That is what the floor is for.',
      'When a group is small, people get to know each other by accident. As it grows, and we want it to grow, that happens less often. The crowd gets bigger, the moments get quicker, and it is easy to stay on the surface while surrounded by people.',
      "Plenty of people come to dance for the dance. It is how they release, and they don't want to be approached or followed up. That is a complete reason to be there. We don't work the floor, and nobody from Kandela will approach you while you dance. A good night can still leave a first impression. If you both want to, it is there to build on later.",
      "We don't want to change what makes the dancefloor special, or turn the workplace into something it isn't. We offer another room beside them. You choose to come, the terms are clear, and leaving is easy. If you'd like to hear from us afterwards, you ask, and every message has a way to stop.",
      'Everyone is 18 or over. A dance community already holds many ages, and we build on that. Some gatherings are built so that ages can mix, and some are shaped for people at a similar stage of life. Each event says who it suits, and you are never asked how old you are.',
      'When people do want to know each other, it takes time, and a low-pressure setting speeds it up. Guards come down and job titles matter less. Workplaces are the same. Colleagues share a room every day and still rarely get a natural way past what they do for a living.',
      'Anything real needs more than one meeting, at work as much as on the floor. A yearly team day gives people one good afternoon, and then everyone goes back to how it was. We would rather build a rhythm: something to do together, then time to talk, then something new, so each experience adds to what a group already shares.',
    ],
  },
  {
    file: 'public/index.html',
    strings: ['A floor lets you let go. A second room lets you stay in touch, if you both want to.'],
  },
  {
    file: 'public/method.html',
    strings: [
      'Most groups meet in one context and stay there. Colleagues stay colleagues. Dancers stay dancers. We add the context that is missing, then another, and over time the group builds a shared history that no single afternoon could.',
    ],
  },
  {
    file: 'public/teams.html',
    strings: [
      'An away-day gives a team one good afternoon, and by the second Monday the rooms, roles and habits are back. A rhythm is different: a small thing together each month, alternating doing and talking, so one good afternoon becomes a habit. It takes time, not a big budget.',
    ],
  },
  {
    file: 'public/join.html',
    strings: [
      'Come for the evening and leave when you like.',
      "Nobody will ask you to do anything you didn't sign up for.",
      "If you'd like to stay in touch, tell your host and we'll show you how. If you wouldn't, that is a complete answer.",
    ],
  },
  {
    file: 'public/safety.html',
    strings: [
      "Kandela hosts don't approach people on a dancefloor to recruit, sell or follow up. We contact you only if you opt in, and every message has a way to stop. Hosts are trained to step in if anyone is pressured, followed or made uncomfortable. You can tell the host on the night, or message us on WhatsApp afterwards.",
    ],
  },
  {
    file: 'public/faq.html',
    strings: [
      "No, not on the floor. Our gatherings are separate from dance nights, and we don't work dancefloors. If you come to a gathering, you set the pace.",
      "No. People often make friends, and sometimes more happens, but it isn't the point. Nobody is matched or ranked.",
      'Every gathering is for people 18 and over. Some are built so that different ages can meet, and some are shaped for people at a similar stage of life. Each event says who it suits, and you are never asked how old you are.',
      "Only if you ask us to. If we host a gathering at a dance night, we invite, we don't chase.",
    ],
  },
  {
    file: 'public/gatherings.html',
    strings: [
      'Every gathering is for people 18 and over. Some are built so that ages can mix, and some are shaped for a similar stage of life. Each event says who it suits.',
    ],
  },
  {
    file: 'public/keeper.html',
    strings: [
      'Welcome people at the door, not on the floor.',
      'Invite once, and accept the first no.',
      'If someone looks uncomfortable, change the subject or the seat, and tell the Keeper.',
      'Ask before taking a photo, and respect the answer.',
      "Never ask for contact details in someone's moment of release. Offer how to opt in, and let them come to you.",
      'Name a person guests can speak to, and make sure they know who it is.',
    ],
  },
  {
    file: 'public/lamplighters.html',
    strings: [
      'Welcome people at the door, not on the floor.',
      'Invite once, and accept the first no.',
      'If someone looks uncomfortable, change the subject or the seat, and tell the Keeper.',
      'Ask before taking a photo, and respect the answer.',
      "Never ask for contact details in someone's moment of release. Offer how to opt in, and let them come to you.",
      'Name a person guests can speak to, and make sure they know who it is.',
    ],
  },
  {
    file: 'public/studios.html',
    strings: ["We don't work your floor. We run a separate gathering that your dancers can choose to come to, or not."],
  },
  {
    file: 'public/spaces.html',
    strings: ["We don't work your floor. We run a separate gathering that your dancers can choose to come to, or not."],
  },
  {
    file: 'public/partners.html',
    strings: ["We don't work your floor. We run a separate gathering that your dancers can choose to come to, or not."],
  },
  {
    file: 'public/follow.html',
    strings: [
      "Don't film or tag people on a dancefloor for our content without clear consent.",
      'Move conversations to WhatsApp, and only with an opt-in.',
      'Describe what a gathering is, not what it will do for someone.',
    ],
  },
];

test('each page carries its C1-C11 block verbatim and at most once, with zero em dashes in new copy', () => {
  for (const { file, strings } of C_BLOCKS) {
    const html = read(file);
    for (const s of strings) {
      const count = html.split(s).length - 1;
      assert.equal(count, 1, `${file} expected 1 occurrence of "${s.slice(0, 48)}", found ${count}`);
      assert.ok(!s.includes('\u2014'), `new copy must not contain em dash: ${s.slice(0, 48)}`);
    }
  }
  assert.ok(!read('public/about.html').includes('\u2014'), 'about.html rewrite has zero em dashes');
  assert.ok(!read('copy-bank.md').includes('\u2014'), 'copy-bank.md has zero em dashes');
});

test('approved logo-explanation removals and About C1 heading hierarchy', () => {
  const about = read('public/about.html');
  assert.ok(!/Two Ks|bent the word|The mark|neither is better/i.test(about));
  assert.equal((about.match(/<h1[ >]/g) || []).length, 1);
  assert.ok(/<h1>About<\/h1>/.test(about));
  const h2s = [...about.matchAll(/<h2[^>]*>([\s\S]*?)<\/h2>/g)].map(m => m[1]);
  assert.deepEqual(h2s, [
    "Why the floor isn't enough on its own",
    'Small groups feel like home. Growing ones need help',
    'Some people come to be left alone',
    'A second room, chosen on purpose',
    'Depth needs time',
    'Continuity is the point',
  ]);
  const manifesto = read('public/manifesto.html');
  assert.ok(manifesto.includes('Candela is the measure of light: how brightly a flame burns, and in which direction.'));
  assert.ok(!/bent it with a K|gave it a heartbeat/i.test(manifesto));
  for (const line of [
    'Familiarity fades as crowds grow. We add a second room beside the dancefloor and the workplace so people can build something lasting across repeated meetings.',
    'We welcome people at the door, leave the dancefloor for dancing, and follow up only when asked.',
    'A shared room opens the door without tying anyone in. You opt in when you want follow-up, leave whenever you like, and stop messages with one reply.',
    'Every gathering is for adults 18 and over. Some bring different ages together and some gather a similar stage of life, and each invitation says who it suits.',
    'Depth takes time, and a low-pressure setting speeds it up. Regular, small meetings give familiarity room to deepen.',
  ]) {
    assert.ok(manifesto.includes(line), `public/manifesto.html missing merged principle: ${line}`);
    assert.ok(!line.includes('\u2014'));
  }

  const manifestoDoc = read('docs/Kandela_Kulture_Manifesto_Final.md');
  assert.ok(!/bent it with a K|gave it a heartbeat|when their guard is down|gatekeeping/i.test(manifestoDoc));
  assert.ok((manifestoDoc.match(/low-pressure/gi) || []).length <= 1);
  assert.ok((manifestoDoc.match(/guards?\s+come\s+down/gi) || []).length <= 1);
  assert.ok(manifestoDoc.includes('Open rooms for adults 18 and over.'));
  assert.ok(manifestoDoc.includes('Build beside the first room.'));
  assert.ok(!fs.existsSync(path.join(ROOT, 'docs', 'Continuity across contexts refined brief and copy bank (v2).md')), 'temporary Continuity dev doc removed after merge');
});

test('canonical copy-bank.md wording matches all shared pages identically', () => {
  const bank = read('copy-bank.md');
  const conduct = C_BLOCKS.find(b => b.file === 'public/keeper.html').strings;
  for (const line of conduct) {
    assert.ok(bank.includes(line), `copy-bank.md missing conduct line: ${line}`);
    assert.ok(read('public/keeper.html').includes(line));
    assert.ok(read('public/lamplighters.html').includes(line));
  }
  const floorPromise = "We don't work your floor. We run a separate gathering that your dancers can choose to come to, or not.";
  assert.ok(bank.includes(floorPromise));
  for (const f of ['public/studios.html', 'public/spaces.html', 'public/partners.html']) {
    assert.ok(read(f).includes(floorPromise), `${f} drifted from canonical C10`);
  }
  for (const lbl of ['Open to everyone 18 and over', 'Built so ages can mix', 'Shaped for a stage of life']) {
    assert.ok(bank.includes(lbl), `copy-bank.md missing audience label: ${lbl}`);
    assert.ok(read('public/gatherings.html').includes(lbl), `gatherings.html missing ${lbl}`);
  }
});

test('retired phrases appear nowhere in public/ (except "scene" for partner dance communities) and capped phrases <=1/page', () => {
  const retiredAlways = [
    /zero\s+pressure/gi,
    /proposition(?:ed|ing)?/gi,
    /guard\s+is\s+down/gi,
    /peel\s+back\s+layers/gi,
    /\bsacred\b/gi,
    /skew\s+youthful/gi,
    /age-sensitive/gi,
    /\bintimacy\b/gi,
    /\bhomeliness\b/gi,
    /that['\u2019]s\s+okay/gi,
    /completely\s+valid/gi,
    /\byoung\b/gi,
    /\byouthful\b/gi,
    /stay\s+young/gi,
    /\bageless\b/gi,
  ];
  for (const file of htmlFiles) {
    const txt = visibleText(read(`public/${file}`));
    for (const rx of retiredAlways) {
      assert.equal(txt.match(rx), null, `${file} contains retired phrase matching ${rx}`);
    }
    const scenes = txt.match(/\bscenes?\b/gi);
    if (scenes) assert.equal(file, 'studios.html', `${file} should not use retired "scene"`);
    assert.ok((txt.match(/low-pressure/gi) || []).length <= 1, `${file} repeats "low-pressure"`);
    assert.ok((txt.match(/guards?\s+come\s+down/gi) || []).length <= 1, `${file} repeats "guards come down"`);
    assert.ok(!/TODO\(owner/i.test(txt), `${file} leaked TODO(owner) into visible copy`);
  }
  for (const file of jsFiles) {
    const src = read(`public/assets/js/${file}`);
    for (const rx of retiredAlways) {
      assert.equal(src.match(rx), null, `${file} contains retired phrase matching ${rx}`);
    }
  }
});

test('events.json validates with and without ageBand; audience labels render publicly and ageBand never leaks', async () => {
  const events = JSON.parse(read('data/events.json'));
  assert.ok(events.length >= 2);
  const gatherings = read('public/gatherings.html');
  const rsvp = read('public/rsvp.html');
  assert.ok(rsvp.includes('This gathering is open to everyone 18 and over. You can leave at any time.'));

  for (const ev of events) {
    assert.ok(validateEventSchema(ev));
    const withoutBand = { ...ev };
    delete withoutBand.ageBand;
    assert.ok(validateEventSchema(withoutBand));
    const withBand = { ...ev, ageBand: '18-29' };
    assert.ok(validateEventSchema(withBand));

    const label = ev.audienceLabel || 'Open to everyone 18 and over';
    assert.ok(gatherings.includes(label), `gatherings.html missing audience label for ${ev.id}`);
    const detailHtml = read(`public/g-${ev.id}.html`);
    assert.ok(detailHtml.includes(label), `g-${ev.id}.html missing audience label`);
    assert.ok(!detailHtml.includes('18-29') && !detailHtml.includes('ageBand'));
  }

  // Verify live Node /api/events exposes audienceLabel without leaking ageBand
  const { createApp } = require('../server/app');
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'kk-cont-'));
  const app = createApp({ dataDir: dir, eventsFile: path.join(ROOT, 'data/events.json'), publicDir: PUB, log: false });
  await new Promise(r => app.server.listen(0, '127.0.0.1', r));
  try {
    const res = await fetch(`http://127.0.0.1:${app.server.address().port}/api/events`);
    const list = await res.json();
    assert.equal(list.length, events.length);
    for (const item of list) {
      assert.ok(item.audience);
      assert.ok(item.audienceLabel);
      assert.ok(!('ageBand' in item), 'ageBand must never leak via /api/events');
      assert.ok(!('sample' in item));
    }
  } finally {
    await new Promise(r => { app.server.closeAllConnections?.(); app.server.close(r); });
    fs.rmSync(dir, { recursive: true, force: true });
  }
});
