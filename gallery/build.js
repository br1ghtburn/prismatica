// Builds the showcase images for the Prismatica theme and the Prismatica Recall plugin.
// Every screenshot inside is the REAL theme.css (via gallery/app.html) or the REAL
// plugin code (via recall/test/harness.html) — nothing is hand-painted.
//   node gallery/build.js            → write the HTML pages
//   node gallery/build.js --render   → also render PNGs with headless Edge
'use strict';
const fs = require('fs');
const path = require('path');
const { execFileSync } = require('child_process');

const ROOT = path.join(__dirname, '..');
const T_DIR = path.join(ROOT, 'gallery');
const P_DIR = path.join(ROOT, 'recall', 'gallery');
fs.mkdirSync(path.join(T_DIR, 'images'), { recursive: true });
fs.mkdirSync(path.join(P_DIR, 'images'), { recursive: true });

const shot = (src, w, h, scale, label, sub, extra = '') => `
<figure class="shot" style="width:${Math.round(w * scale)}px">
  <div class="frame" style="width:${Math.round(w * scale)}px;height:${Math.round(h * scale)}px">
    <iframe src="${src}" style="width:${w}px;height:${h}px;transform:scale(${scale})" scrolling="no"></iframe>${extra}
  </div>${label ? `<figcaption><b>${label}</b>${sub ? `<span>${sub}</span>` : ''}</figcaption>` : ''}
</figure>`;

const page = (css, kicker, title, sub, body, w, h, extraHead = '') => `<!doctype html>
<html><head><meta charset="utf-8"><link rel="stylesheet" href="${css}">${extraHead}
<style>html,body{width:${w}px;height:${h}px}</style></head>
<body><div class="g-head"><div class="g-kicker">${kicker}</div><h1>${title}</h1><p>${sub}</p></div>
${body}
</body></html>`;

const pages = [];   // { dir, name, w, h }
const add = (dir, name, w, h, html) => { fs.writeFileSync(path.join(dir, name + '.html'), html); pages.push({ dir, name, w, h }); };

/* ============================== THEME ============================== */
const LIGHT = [['latte', 'Catppuccin Latte'], ['paper', 'Paper'], ['clinic', 'Clinic'], ['nord', 'Nord Snow'], ['gruvbox', 'Gruvbox Light'], ['rose-pine-dawn', 'Rosé Pine Dawn'], ['everforest', 'Everforest Light'], ['solarized', 'Solarized Light'], ['sakura', 'Sakura']];
const DARK = [['mocha', 'Catppuccin Mocha'], ['macchiato', 'Macchiato'], ['frappe', 'Frappé'], ['oled', 'OLED'], ['nord', 'Nord'], ['dracula', 'Dracula'], ['gruvbox', 'Gruvbox'], ['tokyo-night', 'Tokyo Night'], ['rose-pine', 'Rosé Pine'], ['everforest', 'Everforest'], ['kanagawa', 'Kanagawa'], ['solarized', 'Solarized'], ['one-dark', 'One Dark'], ['scrubs', 'Scrubs'], ['midnight', 'Midnight Blue'], ['graphite', 'Graphite']];
const app = (q) => 'app.html?' + q;
const TK = 'Prismatica · Obsidian theme';

// 1 · all 25 color schemes
{
  const all = [...LIGHT.map(([k, n]) => ['light', k, n]), ...DARK.map(([k, n]) => ['dark', k, n])];
  const cells = all.map(([m, k, n]) => shot(app(`mode=${m}&cls=pz-${m}-${k}&note=project&status=0`), 1200, 760, 0.235, n, m === 'light' ? 'light' : 'dark')).join('');
  add(T_DIR, '1-color-schemes', 1600, 1350, page('gallery.css', TK, '25 color schemes', '9 light and 16 dark schemes, chosen separately for light and dark mode. Each scheme gets its own signature accent, or you can pick one of 14.',
    `<div class="grid" style="grid-template-columns:repeat(5,282px)">${cells}</div>`, 1600, 1350));
}

// 2 · callouts
{
  const col = (note, label, sub) => shot(app(`note=${note}&side=0&status=0`), 760, 1030, 0.64, label, sub);
  add(T_DIR, '2-callouts', 1600, 950, page('gallery.css', TK, '75+ callouts for every kind of note', 'Everyday, study and medical callouts with their own colors and icons, plus 180 short aliases such as [!dx], [!tx] and [!hy].',
    `<div class="row">${col('everyday', 'Everyday', 'projects · meetings · journal · recipes · travel · finance')}${col('studycallouts', 'Study', 'definitions · formulas · vocab · mnemonics · recall')}${col('medcallouts', 'Medical', 'diagnosis · drugs · dosage · labs · red flags · pearls')}</div>`, 1600, 950));
}

// 3 · light vs dark, same note
{
  const body = `<div style="position:relative;width:1488px;height:700px">
    <div class="frame" style="position:absolute;inset:0;width:1488px;height:700px">
      <iframe src="${app('mode=dark&cls=pz-dark-scrubs&note=medical')}" style="width:1240px;height:584px;transform:scale(1.2)" scrolling="no"></iframe>
      <div style="position:absolute;inset:0;clip-path:polygon(0 0,58% 0,42% 100%,0 100%)"><iframe src="${app('mode=light&cls=pz-light-clinic&note=medical')}" style="width:1240px;height:584px;transform:scale(1.2)" scrolling="no"></iframe></div>
      <div style="position:absolute;inset:0;background:linear-gradient(105deg,transparent 49.6%,rgba(203,166,247,.9) 49.7%,rgba(203,166,247,.9) 49.9%,transparent 50%);pointer-events:none"></div>
    </div>
    <div style="position:absolute;left:20px;bottom:18px" class="pill" style="background:#1e1e2e">☀ Clinic · light</div>
    <div style="position:absolute;right:20px;bottom:18px" class="pill" style="background:#1e1e2e">☾ Scrubs · dark</div>
  </div>`;
  add(T_DIR, '3-light-and-dark', 1600, 900, page('gallery.css', TK, 'Light and dark, picked separately', 'The note follows Obsidian\'s light/dark switch. Here the same note is shown in the Clinic and Scrubs schemes, which suit study and clinical notes.', body, 1600, 900));
}

// 4 · formatting elements
{
  add(T_DIR, '4-formatting', 1600, 900, page('gallery.css', TK, 'Every element styled', 'Rainbow headings, colored bold and italic, 8 highlight colors, colored tags, spoilers, tooltips and 26 checkbox styles.',
    `<div class="row">${shot(app('mode=light&cls=pz-light-paper&note=elements&side=0&status=0'), 940, 720, 0.76, 'Paper', 'light')}${shot(app('mode=dark&cls=pz-dark-tokyo-night&note=elements&side=0&status=0'), 940, 720, 0.76, 'Tokyo Night', 'dark')}</div>`, 1600, 900));
}

// 5 · callout styles
{
  const s = (cls, label, sub) => shot(app(`note=study&side=0&status=0&cls=${cls}`), 900, 640, 0.79, label, sub);
  add(T_DIR, '5-callout-styles', 1600, 1300, page('gallery.css', TK, 'Four callout styles', 'Switch the look of every callout at once in Style Settings → Prismatica → Elements.',
    `<div class="grid" style="grid-template-columns:repeat(2,711px);gap:24px 30px">${s('pz-callout-soft', 'Soft', 'tinted, side bar (default)')}${s('pz-callout-outlined', 'Outlined', '')}${s('pz-callout-banner', 'Banner', 'filled title')}${s('pz-callout-minimal', 'Minimal', 'Obsidian shape')}</div>`, 1600, 1300));
}

// 6 · sidebar & layout
{
  const s = (q, label, sub) => shot(app(q + '&status=0'), 640, 860, 0.57, label, sub);
  add(T_DIR, '6-sidebar-and-layout', 1600, 800, page('gallery.css', TK, 'Rainbow folders and layout options', 'Color folders by position, by depth or with your accent, then add pill tabs, card layout or another scheme.',
    `<div class="row" style="gap:22px">${s('note=study&cls=pz-rainbow-position', 'By position', 'default')}${s('note=study&cls=pz-rainbow-depth', 'By depth', 'stable in long trees')}${s('note=study&cls=pz-rainbow-accent pz-dark-nord', 'Accent only', 'Nord')}${s('note=project&cls=pz-card-layout pz-tabs-pills pz-dark-rose-pine pz-folder-files-tint', 'Card layout', 'pill tabs · Rosé Pine')}</div>`, 1600, 800));
}

/* ============================== RECALL ============================== */
const RK = 'Prismatica Recall · Obsidian plugin';
const H = (q) => '../test/harness.html?' + q;
const PCSS = '../../gallery/gallery.css';

// 1 · card formats
{
  const card = (type, front, back) => `<div class="pr-card pr-card-${type}" style="min-height:0;padding:14px 18px;font-size:14px;width:100%"><div class="pr-front">${front}</div><div class="pr-divider" style="margin:9px 0"></div><div class="pr-back">${back}</div></div>`;
  const src = (lines) => `<pre class="src">${lines}</pre>`;
  const r = (title, code, cards) => `<div class="cf-row"><div class="cf-label">${title}</div>${src(code)}<div class="arrow">→</div><div class="cf-cards">${cards}</div></div>`;
  const K = (s) => `<b>${s}</b>`;
  const body = `<div class="pr-modal" style="width:auto;max-height:none;background:none">
  ${r('Basic', `What is the capital of Japan?${K('::')}Tokyo`, card('basic', '<p>What is the capital of Japan?</p>', '<p>Tokyo</p>'))}
  ${r('Both ways', `Photosynthesis${K(':::')}Light → sugar + O₂`, card('basic', '<p>Photosynthesis</p>', '<p>Light → sugar + O₂</p>') + card('reversed', '<p>Light → sugar + O₂</p>', '<p>Photosynthesis</p>'))}
  ${r('Multi-line', `Primary colors of light?\n${K('?')}\nRed, green, blue`, card('multi', '<p>Primary colors of light?</p>', '<p>Red, green, blue</p>'))}
  ${r('Cloze', `The ${K('{{c1::')}nucleus${K('}}')} stores ${K('{{c2::')}DNA${K('}}')}.`, card('cloze', '<p>The <span class="pr-cloze-blank">[…]</span> stores DNA.</p>', '<p>The <span class="pr-cloze-answer">nucleus</span> stores DNA.</p>') + card('cloze', '<p>The nucleus stores <span class="pr-cloze-blank">[…]</span>.</p>', '<p>The nucleus stores <span class="pr-cloze-answer">DNA</span>.</p>'))}
  ${r('Callout', `${K('&gt; [!flashcard]')} First Moon landing?\n&gt; 1969 · Apollo 11`, card('callout', '<p>First Moon landing?</p>', '<p>1969 · Apollo 11</p>'))}
  </div>`;
  const head = `<link rel="stylesheet" href="../../gallery/obsidian-base.css"><link rel="stylesheet" href="../../theme.css"><link rel="stylesheet" href="../styles.css">
  <style>
    body.theme-dark { background: radial-gradient(ellipse 50% 60% at 88% 10%, rgba(203,166,247,.18), transparent 70%), radial-gradient(ellipse 45% 55% at 5% 100%, rgba(137,180,250,.13), transparent 70%), #11111b; padding: 44px 56px; font-family: "Segoe UI Variable Text","Segoe UI",system-ui,sans-serif; }
    .cf-row { display: grid; grid-template-columns: 130px 560px 40px 1fr; align-items: center; gap: 18px; margin-bottom: 18px; }
    .cf-label { font-size: 18px; font-weight: 750; color: #cdd6f4; }
    .src { margin: 0; padding: 14px 18px; border-radius: 10px; background: #181825; border: 1px solid #313244; font: 15px/1.55 "Cascadia Code", Consolas, monospace; color: #bac2de; white-space: pre-wrap; }
    .src b { color: #cba6f7; }
    .cf-cards { display: flex; gap: 14px; }
    .cf-cards .pr-card p { margin: 0; }
  </style>`;
  const html = page(PCSS, RK, 'Write cards right in your notes', 'Five formats. Tag a note #flashcards (or #flashcards/Deck) and every card in it is picked up automatically.', body, 1600, 800, head).replace('<body>', '<body class="theme-dark">');
  add(P_DIR, '1-card-formats', 1600, 800, html);
}

// 2 · review flow
{
  const s = (q, n, label, sub) => shot(H(q + '&bare=1'), 740, 520, 0.62, `<span class="step">${n}</span> ${label}`, sub);
  add(P_DIR, '2-review-flow', 1600, 600, page(PCSS, RK, 'Review like Anki, without leaving Obsidian', 'Read the question, reveal the answer, and rate it. Each button shows when you\'ll see the card next. You can do it all from the keyboard: Space, then 1–4.',
    `<div class="row" style="gap:16px">${s('view=front', 1, 'Read', 'Space reveals')}<div class="arrow">→</div>${s('view=back&skip=2', 2, 'Rate', 'Again · Hard · Good · Easy')}<div class="arrow">→</div>${s('view=done', 3, 'Done', 'streak + next due')}</div>`, 1600, 600));
}

// 3 · decks & folders
{
  const menu = `<div class="menu" style="left:96px;top:118px">
    <div>New note</div><div>New folder</div><hr>
    <div class="hl"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="m12.83 2.18a2 2 0 0 0-1.66 0L2.6 6.08a1 1 0 0 0 0 1.83l8.58 3.91a2 2 0 0 0 1.66 0l8.58-3.9a1 1 0 0 0 0-1.83Z"/><path d="m22 17.65-9.17 4.16a2 2 0 0 1-1.66 0L2 17.65"/><path d="m22 12.65-9.17 4.16a2 2 0 0 1-1.66 0L2 12.65"/></svg>Review flashcards in folder (24)</div>
    <div>Open flashcard decks for this folder</div><hr><div>Rename…</div><div>Delete</div></div>`;
  add(P_DIR, '3-decks-and-folders', 1600, 700, page(PCSS, RK, 'Decks, folders and a review calendar', 'Decks come from tags. Pick a folder to review only one subject: from the folder menu, by right-clicking a folder, or from the command palette.',
    `<div class="row" style="gap:22px">${shot(H('view=decks&bare=1'), 740, 660, 0.66, 'Whole vault', '16-week calendar + forecast')}${shot(H('view=decks&folder=School&bare=1'), 740, 660, 0.66, 'Only “School”', 'subfolders included')}${shot('../../gallery/' + app('note=study&status=0&menu=Study'), 760, 660, 0.66, 'Right-click a folder', 'starts a session')}</div>`, 1600, 700));
}

// 4 · stats
{
  add(P_DIR, '4-statistics', 1600, 940, page(PCSS, RK, 'Statistics that keep you going', 'Activity calendar, reviews per day, retention, time studied, answer breakdown, card maturity and the cards you forget most. Works for the whole vault or one folder.',
    `<div class="row" style="gap:30px">${shot(H('view=stats&range=30&bare=1'), 740, 1010, 0.62, '30 days', 'whole vault · Mocha')}${shot(H('view=stats&range=365&mode=light&folder=School&cls=pz-light-clinic&bare=1'), 740, 1010, 0.62, '1 year', 'folder “School” · Clinic')}${shot(H('view=stats&range=7&cls=pz-dark-tokyo-night&bare=1'), 740, 1010, 0.62, '7 days', 'Tokyo Night')}</div>`, 1600, 940));
}

// 5 · styles
{
  const s = (q, label, sub) => shot(H('view=back&bare=1&' + q), 740, 520, 0.47, label, sub);
  add(P_DIR, '5-card-styles', 1600, 500, page(PCSS, RK, 'Matches every Prismatica scheme', 'Pick a card style and answer-button style in Style Settings → Prismatica → Flashcards.',
    `<div class="row" style="gap:18px">${s('cls=', 'Raised', 'Mocha · tinted')}${s('mode=light&cls=pz-recall-index', 'Index card', 'Latte · lined paper')}${s('skip=3&cls=pz-recall-solid-buttons%20pz-dark-tokyo-night', 'Solid buttons', 'Tokyo Night')}${s('skip=1&cls=pz-recall-flat%20pz-recall-outline-buttons%20pz-dark-gruvbox', 'Flat + outline', 'Gruvbox')}</div>`, 1600, 500));
}

// 6 · reading view
{
  const src = `<pre style="margin:0;width:460px;padding:18px 22px;border-radius:12px;background:#181825;border:1px solid #313244;font:14.5px/1.7 'Cascadia Code',Consolas,monospace;color:#bac2de;white-space:pre-wrap;box-shadow:0 18px 50px rgba(0,0,0,.55)"><span style="color:#f38ba8;font-weight:700"># Organelles</span>
What is the powerhouse of the cell?<b style="color:#cba6f7">::</b>The **mitochondria**
Ribosome<b style="color:#cba6f7">:::</b>Site of protein synthesis
The <b style="color:#cba6f7">{{c1::</b>nucleus<b style="color:#cba6f7">}}</b> stores the cell's <b style="color:#cba6f7">{{c2::</b>DNA<b style="color:#cba6f7">::</b>molecule<b style="color:#cba6f7">}}</b>.

What are the phases of mitosis?
<b style="color:#cba6f7">?</b>
Prophase, metaphase, anaphase, telophase</pre>`;
  add(P_DIR, '6-reading-view', 1600, 620, page(PCSS, RK, 'Your notes become a study sheet', 'In reading view, answers and cloze words stay blurred until you hover them, so the note itself works for self-testing.',
    `<div class="row" style="gap:22px"><figure class="shot">${src}<figcaption><b>What you write</b></figcaption></figure><div class="arrow">→</div>${shot(H('view=reading'), 640, 380, 0.7, 'Reading view', 'blurred until hover')}${shot(H('view=reading&cls=pz-recall-no-blur'), 640, 380, 0.7, 'On hover', 'answer revealed')}</div>`, 1600, 620));
}

console.log(`Wrote ${pages.length} gallery pages`);

/* ============================== RENDER ============================== */
if (process.argv.includes('--render')) {
  const edge = ['C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe', 'C:/Program Files/Microsoft/Edge/Application/msedge.exe'].find(p => fs.existsSync(p));
  for (const p of pages) {
    const file = path.join(p.dir, p.name + '.html');
    const out = path.join(p.dir, 'images', p.name + '.png');
    const url = 'file:///' + file.replace(/\\/g, '/');
    execFileSync(edge, ['--headless=new', '--disable-gpu', '--hide-scrollbars', '--allow-file-access-from-files', `--window-size=${p.w},${p.h}`, `--screenshot=${out}`, url], { stdio: 'ignore' });
    console.log('rendered', path.relative(ROOT, out));
  }
}
