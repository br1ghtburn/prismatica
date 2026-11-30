<h1 align="center">Prismatica</h1>

<p align="center">
  <b>25 color schemes and a deep bag of options for every kind of note: projects, journals, reading, code, study and clinical notes.</b>
</p>

<p align="center">
  <img src="./thumbnail/screenshot@3x.png" alt="Prismatica theme preview" width="760">
</p>

---

## ✨ Highlights

- **25 color schemes**: 9 light and 16 dark, including Catppuccin, Nord, Dracula, Gruvbox, Tokyo Night, Rosé Pine, Everforest, Kanagawa, Solarized, One Dark and originals like **Paper**, **Clinic**, **Sakura**, **Scrubs**, **Midnight Blue** and **Graphite**.
- **14 accent colors**, or let each scheme use its own signature color.
- **75+ custom callouts** (180 names with aliases) for projects, meetings, reading, writing, recipes, travel, finance, code, study and medicine.
- **26 checkbox styles** such as `[/]` in progress, `[>]` forwarded, `[!]` important and `[*]` star.
- **Rainbow folders**, colored by position or by depth.
- **Colored tags**: `#project`, `#idea`, `#book`, `#todo`, `#bug` and more get their own colors automatically.
- **Typography controls**: serif, humanist, rounded or mono fonts, any installed font, heading color modes and heading sizes.
- **Layout options**: card layout, dim inactive panes, active-line highlight, pill or underline tabs.
- **Active-recall tools**: blurred `[!recall]` and `[!flashcard]` callouts and hover-to-reveal spoilers.
- **Works without plugins.** Install [Style Settings](https://github.com/mgmeyers/obsidian-style-settings) to change the options.
- **Built to survive Obsidian updates.** Colors are applied through Obsidian's own CSS variables rather than by restyling internal elements, so callouts, Canvas, Bases and properties keep working. Supports RTL languages.

---

## 🖼️ Gallery

![25 color schemes](./gallery/images/1-color-schemes.png)
![Callouts for every kind of note](./gallery/images/2-callouts.png)
![Light and dark](./gallery/images/3-light-and-dark.png)
![Every element styled](./gallery/images/4-formatting.png)
![Four callout styles](./gallery/images/5-callout-styles.png)
![Rainbow folders and layout options](./gallery/images/6-sidebar-and-layout.png)

<sub>These images are rendered from the real `theme.css`. Rebuild them with `node gallery/build.js --render`.</sub>

---

## 📦 Installation

**From Obsidian:** Settings → Appearance → Themes → **Manage** → search for **Prismatica** → Install and use.

**Manually:**
1. Download `theme.css` and `manifest.json` from the [latest release](../../releases/latest).
2. Put them in `<your vault>/.obsidian/themes/Prismatica/`.
3. Select **Prismatica** under Settings → Appearance → Themes.

**Recommended:** install the **Style Settings** community plugin, then open Settings → Style Settings → **Prismatica**.

---

## 🎨 Color schemes

| Light mode | Dark mode |
| --- | --- |
| Catppuccin Latte *(default)* | Catppuccin Mocha *(default)* |
| Paper | Catppuccin Macchiato |
| Clinic | Catppuccin Frappé |
| Nord Snow | OLED |
| Gruvbox Light | Nord |
| Rosé Pine Dawn | Dracula |
| Everforest Light | Gruvbox |
| Solarized Light | Tokyo Night |
| Sakura | Rosé Pine |
| | Everforest |
| | Kanagawa |
| | Solarized |
| | One Dark |
| | Scrubs |
| | Midnight Blue |
| | Graphite |

Light and dark schemes are chosen separately, so the theme follows Obsidian's light/dark switch. Every scheme was checked for readable text contrast.

---

## ⚙️ Options

All options are in **Settings → Style Settings → Prismatica**.

| Section | Options |
| --- | --- |
| **Color scheme** | Light scheme · dark scheme · accent color · higher contrast · colorful title bar |
| **Typography** | Body font (default / serif / humanist / rounded / mono) · heading font · custom font · heading colors (rainbow / accent / accent fade / plain) · heading sizes (compact / default / large) · underline H1–H2 · bold & italic colors (warm / accent / cool / plain) |
| **Editor & layout** | Readable line width · active-line highlight · card layout · dim inactive panes · tab style (default / pills / underline) · hide scrollbars · hide status bar |
| **Elements** | Callout style (soft / outlined / banner / minimal) · callout corner radius · recall blur · alternate checkboxes · round checkboxes · tag style (pill / square / text) · semantic tag colors · striped tables · accent table headers · diagram inversion |
| **Sidebar** | Folder colors (rainbow by position / by depth / accent only / off) · tint file names with their folder color |
| **Flashcards** | Card style (raised / index card / flat) · answer buttons (tinted / solid / outline) · blur answers in notes (for [Prismatica Recall](#-prismatica-recall--flashcards)) |

---

## 💬 Callouts

Use them like any Obsidian callout:

```markdown
> [!decision] Use SQLite for local storage
> Fast, simple, and no server needed.
```

### Everyday
| Callout | Aliases |
| --- | --- |
| `project` | |
| `task` | `action`, `action-item` |
| `meeting` | `agenda` |
| `decision` | |
| `reminder` | |
| `journal` | `diary`, `reflection` |
| `habit` | `routine` |
| `pros` / `cons` | `pro` / `con` |
| `book` | `reading` |
| `article` | `paper` |
| `bookmark` | `resource`, `link` |
| `hypothesis` | `experiment` |
| `snippet` | `code` |
| `writing` | `character`, `plot`, `scene` |
| `recipe` | `ingredients` |
| `travel` | `place`, `location` |
| `finance` | `budget`, `money` |

### Study
| Callout | Aliases |
| --- | --- |
| `definition` | `def`, `term` |
| `formula` | `equation` |
| `theorem` | `law`, `rule` |
| `proof` | |
| `vocab` | `vocabulary`, `translation` |
| `key-point` | `takeaway`, `key` |
| `idea` | |
| `goal` | |
| `source` | `citation`, `reference` |
| `timeline` | `date` |
| `command` | `terminal` |
| `mnemonic` | |
| `high-yield` | `hy` |
| `recall` | `flashcard`, `quiz`: content stays **blurred until you hover** |

<details>
<summary><b>Medical & clinical (48 callouts)</b></summary>

| Group | Callouts (aliases) |
| --- | --- |
| Basics | `definition`, `epidemiology` (`epi`), `etiology` (`causes`, `risk-factors`), `pathophysiology` (`pathophys`, `mechanism`), `genetics`, `anatomy`, `histology` (`micro`) |
| Workup | `history` (`hx`), `symptoms` (`sx`, `signs`, `presentation`), `exam` (`pe`), `vitals`, `labs` (`workup`, `investigations`), `imaging`, `normal-values` (`ranges`), `ecg` (`ekg`), `calc` (`score`) |
| Diagnosis | `diagnosis` (`dx`), `differential` (`ddx`), `red-flag` (`emergency`, `urgent`), `complication`, `prognosis`, `infection` (`bug-drug`) |
| Treatment | `treatment` (`tx`, `management`), `medication` (`drug`, `rx`, `pharm`), `dosage` (`dose`), `moa`, `pk`, `side-effects` (`ae`), `contraindication` (`ci`), `interaction`, `antidote`, `toxicology` (`tox`), `procedure`, `guideline`, `prevention` (`screening`) |
| Care | `pediatrics` (`peds`, `pregnancy`), `geriatrics`, `nursing`, `patient-education` |
| Learning | `case` (`vignette`), `clinical-pearl` (`pearl`), `boards` (`usmle`, `exam-tip`) |
| SOAP notes | `subjective`, `objective`, `assessment`, `plan` |

</details>

### Callout modifiers
Add these after a `|`, for example `> [!note|no-icon center]`:

| Modifier | Effect |
| --- | --- |
| `no-icon` | Hides the icon |
| `no-bg` | Transparent background |
| `center` | Centers the text |
| `blur` | Blurs the content until hover |
| `float-right` | Half-width box beside the text |

---

## ☑️ Checkboxes

| Syntax | Meaning | Syntax | Meaning |
| --- | --- | --- | --- |
| `[/]` | in progress | `[i]` | info |
| `[-]` | cancelled | `[I]` | idea |
| `[>]` | forwarded | `[p]` / `[c]` | pro / con |
| `[<]` | scheduled | `[b]` | bookmark |
| `[?]` | question | `[l]` | location |
| `[!]` | important | `[k]` | key |
| `[*]` | star | `[w]` | win |
| `["]` | quote | `[u]` / `[d]` | up / down |
| `[f]` | hot | `[S]` | savings |
| `[r]` | review again | `[a]` | ask someone |
| `[n]` | note it | `[e]` | emergency |
| `[m]` | medication given | `[t]` | result pending |

---

## 🏷️ Colored tags

Nested tags keep the parent's color, so `#project/website` is colored like `#project`.

| Color | Tags |
| --- | --- |
| Green | `project` `goal` `done` `physiology` `treatment` |
| Yellow | `idea` `highyield` `hy` |
| Blue | `todo` `question` `work` `meeting` |
| Sapphire | `book` `reading` `article` `paper` `research` |
| Pink | `journal` `diary` `personal` `mnemonic` `recall` |
| Mauve | `review` `revise` |
| Lavender | `writing` `quote` `micro` `histology` |
| Teal | `code` `dev` `programming` `drug` `med` `pharm` |
| Red | `important` `urgent` `disease` `pathology` |
| Maroon | `bug` `blocked` |
| Rosewater | `inbox` `wip` `draft` |
| Peach | `symptom` `sign` |
| Sky | `lab` `labs` |
| Flamingo | `anatomy` |

---

## 🧰 Extras

| What | How |
| --- | --- |
| Colored highlights | `<mark class="red">` (also `peach`, `yellow`, `green`, `teal`, `blue`, `purple`, `pink`) |
| Hover tooltips | `<abbr title="Application programming interface">API</abbr>` |
| Spoiler | `<span class="spoiler">hidden answer</span>` |
| Keyboard keys | `<kbd>Ctrl</kbd>` |
| Value flags | `<span class="lab-hi">`, `lab-lo`, `lab-crit`, `lab-ok` (high ↑, low ↓, critical, normal) |
| Invert diagrams in dark mode | `![[diagram.png\|invert]]` |
| Image placement | `\|center`, `\|left`, `\|right`, `\|round`, `\|border` (combine, e.g. `\|invert center`) |

### Per-note `cssclasses`

| cssclass | Effect |
| --- | --- |
| `plain-headings` | Headings in normal text color |
| `plain-decor` | Bold and italic in normal text color |
| `striped` | Striped tables |
| `wide-tables` | Tables fill the full width |
| `lab-table` | Compact tables with aligned numbers |
| `img-grid` | Images side by side |
| `wide` | Ignores the readable line width |
| `compact` | Tighter spacing for dense notes |
| `hide-properties` | Hides the properties box |

---

## 🃏 Prismatica Recall — flashcards

Prismatica has a companion plugin, **[Prismatica Recall](https://github.com/br1ghtburn/prismatica-recall)**, for Anki-style spaced repetition inside your notes:

```markdown
#flashcards/spanish
la biblioteca::the library
The {{c1::mitochondria}} is the powerhouse of the cell.
```

- Five card formats: `Q::A`, `Q:::A`, multi-line `?`, cloze `{{ }}` and `> [!flashcard]` callouts.
- Again / Hard / Good / Easy scheduling, decks from tags, daily limits, streaks and a 7-day forecast.
- Review one folder at a time, and a statistics page with an activity calendar, retention and your most-forgotten cards.
- Its review window, decks and buttons are styled to match every Prismatica color scheme.

---

## 🔌 Plugin support

- **Prismatica Recall**: full styling, plus card and button styles in Style Settings.
- **Style Settings**: every option.
- **Kanban**: lanes follow your accent color.
- **Canvas, Bases, Graph view and properties** use the theme colors through Obsidian's own variables.

---

## 🛠️ Building from source

The theme is assembled from `src/*.css` by a small Python script. The script also generates the palettes, the Style Settings option lists, the checkbox, tag and folder rules, and the colors.

```bash
python build.py                                   # writes theme.css + manifest.json
python build.py --install "/path/to/your/vault"   # also copies them into the vault
```

| Path | Contents |
| --- | --- |
| `build.py` | Color schemes, checkboxes, tags, rainbow folders and the build |
| `src/00-settings.css` | Style Settings definitions |
| `src/20-base.css` | Mapping onto Obsidian's CSS variables |
| `src/30-editor.css` | Text, headings, tables, images, cssclasses |
| `src/40-callouts.css` | All callouts and callout styles |
| `src/50-ui.css` | Checkboxes, folders, tabs, layout options |
| `thumbnail/` | Source and renders of the preview image |

To add a color scheme, add one line of 26 hex colors to `LIGHT` or `DARK` in `build.py`.

**Releasing:** bump `VERSION` in `build.py`, run `python build.py`, commit, then push a tag with the same version (`git tag 2.1.3; git push origin 2.1.3`). GitHub Actions builds the release and attaches signed build-provenance attestations.

---

## 🙏 Credits

- Inspired by the feature set of [AnuPpuccin](https://github.com/AnubisNekhet/AnuPpuccin). Prismatica is a from-scratch rewrite.
- Palettes adapted from [Catppuccin](https://github.com/catppuccin/catppuccin), Nord, Dracula, Gruvbox, Tokyo Night, Rosé Pine, Everforest, Kanagawa, Solarized and One Dark.
- Icons are Obsidian's built-in [Lucide](https://lucide.dev) set.

## 📄 License

[MIT](./LICENSE)
