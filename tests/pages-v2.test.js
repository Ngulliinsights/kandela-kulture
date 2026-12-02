'use strict';
// Static checks for the three rebuilt pages and their assets. Run: node --test tests/*.test.js
const { test } = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs'), path = require('node:path'), { spawnSync } = require('node:child_process');
const PUB = path.join(__dirname, '..', 'public');
const PAGES = { 'method-examples': ['css/method-mixer.css', 'js/method-mixer.js', 'score'], 'role-interest': ['css/role-interest.css', 'js/role-interest.js', 'orbit'], 'flame-passing': ['css/flame-passing.css', 'js/flame-passing.js', 'lineage'] };
const read = f => fs.readFileSync(path.join(PUB, f), 'utf8');
const each = fn => Object.entries(PAGES).forEach(([p, a]) => fn(p, read(p + '.html'), a));
const mainOf = h => h.slice(h.indexOf('<main'), h.indexOf('</main>'));

test('every page has the essentials and its own assets', () => each((p, h, [css, js]) => {
  assert.match(h, /<html lang="en"/, p); assert.match(h, /<title>[^<]{8,}<\/title>/, p); assert.match(h, /<meta name="description" content="[^"]{20,}"/, p);
  assert.equal((h.match(/<h1[ >]/g) || []).length, 1, p + ' h1 count'); assert.ok(h.includes(`assets/${css}`), p + ' css'); assert.ok(h.includes(`assets/${js}`), p + ' js');
  assert.ok(fs.existsSync(path.join(PUB, 'assets', css)) && fs.existsSync(path.join(PUB, 'assets', js)));
}));
test('heading levels never skip, ids are unique, no inline style or script', () => each((p, h) => {
  const m = mainOf(h); let last = 1; for (const x of m.matchAll(/<h([2-6])[ >]/g)) { assert.ok(+x[1] <= last + 1 || last === 1 && +x[1] === 2, `${p}: h${x[1]} after h${last}`); last = +x[1]; }
  const ids = [...h.matchAll(/ id="([^"]+)"/g)].map(x => x[1]); assert.equal(new Set(ids).size, ids.length, p + ' duplicate ids: ' + ids.filter((x, i) => ids.indexOf(x) !== i));
  assert.ok(!/ style="/.test(m), p + ' inline style'); assert.ok(!/<script(?![^>]*\bsrc=)/.test(h), p + ' inline script'); assert.ok(!/ on[a-z]+="/.test(m), p + ' inline handler');
}));
test('in-page anchors and label targets exist', () => each((p, h) => {
  const ids = new Set([...h.matchAll(/ id="([^"]+)"/g)].map(x => x[1]));
  for (const x of mainOf(h).matchAll(/href="#([^"]+)"/g)) assert.ok(ids.has(x[1]), `${p}: missing anchor #${x[1]}`);
  for (const x of mainOf(h).matchAll(/<label[^>]* for="([^"]+)"/g)) assert.ok(ids.has(x[1]), `${p}: label for missing #${x[1]}`);
  for (const x of mainOf(h).matchAll(/aria-(?:labelledby|describedby|controls)="([^"]+)"/g)) for (const id of x[1].split(' ')) assert.ok(ids.has(id), `${p}: aria reference to missing #${id}`);
}));
test('every form control is labelled', () => each((p, h) => {
  const m = mainOf(h);
  for (const x of m.matchAll(/<(input|select|textarea)\b([^>]*)>/g)) { const a = x[2]; if (/type="(hidden|checkbox|radio)"/.test(a) || /name="website"/.test(a)) continue; const id = (a.match(/ id="([^"]+)"/) || [])[1]; assert.ok(/aria-label=/.test(a) || (id && new RegExp(`<label[^>]* for="${id}"`).test(m)), `${p}: unlabelled ${a.slice(0, 60)}`); }
  for (const x of m.matchAll(/<input[^>]*type="(checkbox|radio)"[^>]*>/g)) { const i = m.indexOf(x[0]); const before = m.slice(Math.max(0, i - 400), i); assert.ok(/<label[^>]*>(?:(?!<\/label>).)*$/s.test(before), `${p}: checkbox or radio outside a label: ${x[0].slice(0, 60)}`); }
}));
test('buttons that look like buttons are not inside paragraphs (the prose-link style would strip their background)', () => each((p, h) => {
  for (const x of mainOf(h).matchAll(/<p[ >](?:(?!<\/p>).)*?<a class="bt[^"]*"/gs)) assert.fail(`${p}: .bt link inside a <p>`);
}));
test('pattern files and the sprite exist for both colourways', () => each((p, h, [, , pat]) => {
  assert.ok(h.includes('pt-' + pat), p + ' uses its pattern'); for (const m of ['dark', 'light']) { const f = path.join(PUB, 'assets/patterns', `${pat}-${m}.svg`); assert.ok(fs.existsSync(f), f); assert.ok(fs.statSync(f).size < 12 * 1024, pat + '-' + m + ' too big'); assert.match(fs.readFileSync(f, 'utf8'), /<title id="t">/); }
  const css = read('assets/' + PAGES[p][0]); assert.ok(css.includes(`patterns/${pat}-dark.svg`) && css.includes(`patterns/${pat}-light.svg`), p + ' css wires both');
  const sp = read('assets/roles.svg'); for (const id of ['rg-keeper', 'rg-lamplighter', 'rg-flame', 'rg-partner', 'rg-core']) assert.ok(sp.includes(`id="${id}"`), id);
}));
test('CSS relative URLs resolve from the CSS directory', () => {
  for (const file of fs.readdirSync(path.join(PUB, 'assets/css')).filter(f => f.endsWith('.css'))) {
    const css = read(`assets/css/${file}`);
    for (const match of css.matchAll(/url\((['"]?)([^)'"]+)\1\)/g)) {
      const url = match[2];
      if (url.startsWith('#') || /^(?:data:|https?:|\/)/.test(url)) continue;
      assert.ok(fs.existsSync(path.resolve(PUB, 'assets/css', url)), `${file}: missing ${url}`);
    }
  }
});
test('scripts parse, avoid eval and document.write, and respect reduced motion', () => each((p, h, [css, js]) => {
  const f = path.join(PUB, 'assets', js); assert.equal(spawnSync(process.execPath, ['--check', f]).status, 0, js + ' syntax');
  const s = read('assets/' + js); assert.ok(!/\beval\(|new Function|document\.write/.test(s), js); assert.match(s, /prefers-reduced-motion/, js + ' respects reduced motion where it animates in script');
  assert.match(read('assets/' + css), /@media \(prefers-reduced-motion:reduce\)/, css);
}));
test('the form posts safely: honeypot, consent, endpoint and fallback', () => {
  const h = read('role-interest.html'), s = read('assets/js/role-interest.js');
  assert.match(h, /data-endpoint="\/api\/role-interest"/); assert.match(h, /name="website" tabindex="-1" autocomplete="off"/); assert.match(h, /name="consent"/); assert.match(s, /\/api\/enquiry/); assert.match(s, /wa\.me/);
  assert.ok(!/localStorage|sessionStorage/.test(s), 'no personal data is stored in the browser');
});
test('role-interest accepts hash and query deep links', () => {
  const s = read('assets/js/role-interest.js');
  assert.match(s, /function roleFromUrl/);
  assert.match(s, /new URLSearchParams\(location\.search\)/);
  assert.match(s, /location\.hash\.slice\(1\)/);
});
test('method composer: state in the URL, accredited-provider note for first aid, print styles', () => {
  const s = read('assets/js/method-mixer.js'), c = read('assets/css/method-mixer.css'), h = read('method-examples.html');
  assert.match(s, /history\.replaceState/); assert.match(s, /accredited provider/); assert.match(c, /@media print/); assert.match(h, /data-acc="1"/);
});

test('no <header> or <footer> element inside the rebuilt content (the site styles those as page chrome and gives them a shared view-transition name)', () => each((p, h) => {
  const m = mainOf(h); assert.ok(!/<header[ >]/.test(m) && !/<footer[ >]/.test(m), p + ' has header/footer inside main');
  assert.equal((h.match(/<header[ >]/g) || []).length, 1, p + ' must have exactly one header (the site header)');
}));
