"""Build script for the Prismatica Obsidian theme.

Generates the palette layer, Style Settings option lists, checkboxes, tags and
rainbow folders, then concatenates src/*.css into dist/theme.css.

    python build.py [--install "<vault path>"]
"""
import json
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).parent
SRC = ROOT / "src"
DIST = ROOT  # theme.css + manifest.json live at the repo root (required by Obsidian)
THEME_NAME = "Prismatica"
VERSION = "2.1.2"

ACCENTS = ["rosewater", "flamingo", "pink", "mauve", "red", "maroon", "peach",
           "yellow", "green", "teal", "sky", "sapphire", "blue", "lavender"]
NEUTRALS = ["text", "subtext1", "subtext0", "overlay2", "overlay1", "overlay0",
            "surface2", "surface1", "surface0", "base", "mantle", "crust"]
NAMES = ACCENTS + NEUTRALS

# ---------------------------------------------------------------------------
# Color schemes: (class suffix, label, signature accent, 14 accents + 12 neutrals)
# Accent order: rosewater flamingo pink mauve red maroon peach yellow green
#               teal sky sapphire blue lavender
# Neutral order: text subtext1 subtext0 overlay2 overlay1 overlay0
#                surface2 surface1 surface0 base mantle crust
# The first entry of each list is the default (applied with no class).
# ---------------------------------------------------------------------------
LATTE_ACC = "dc8a78 dd7878 ea76cb 8839ef d20f39 e64553 fe640b df8e1d 40a02b 179299 04a5e5 209fb5 1e66f5 7287fd"
MOCHA_ACC = "f5e0dc f2cdcd f5c2e7 cba6f7 f38ba8 eba0ac fab387 f9e2af a6e3a1 94e2d5 89dceb 74c7ec 89b4fa b4befe"
SOLAR_ACC_D = "d6a99a e0828a d33682 8f8fd8 dc322f e0605e cb4b16 b58900 859900 2aa198 35a9c9 2f96b4 268bd2 8b8fd8"
SOLAR_ACC_L = "b0705e c0505a d33682 6c71c4 dc322f b03a36 cb4b16 a07800 6f8000 1f8a82 2190a8 1f7fa0 268bd2 5f63b8"

LIGHT = [
    ("latte", "Catppuccin Latte", "mauve",
     LATTE_ACC + " 4c4f69 5c5f77 6c6f85 7c7f93 8c8fa1 9ca0b0 acb0be bcc0cc ccd0da eff1f5 e6e9ef dce0e8"),
    ("paper", "Paper", "maroon",
     LATTE_ACC + " 463f36 5a544a 6b6458 7b7466 8f8776 a59c8a bfb6a3 cfc6b3 ddd5c4 f7f3ea efe9dc e6dfcf"),
    ("clinic", "Clinic", "blue",
     LATTE_ACC + " 1f2d3d 435365 566678 6b7b8d 8291a2 9aa8b7 b6c2cf ccd5df dde4eb ffffff f4f7fa e9eef3"),
    ("nord", "Nord Snow", "sapphire",
     "a87a72 b06b70 a6608f 9a6e98 bf616a a3484f c4744a a37b1f 6e8e4d 5c9a99 4d8fa6 4f84a8 5e81ac 7686b8"
     " 2e3440 3b4252 4c566a 5a6478 6b768b 7f8a9f 98a2b5 aeb8c9 c2cad8 eceff4 e5e9f0 d8dee9"),
    ("gruvbox", "Gruvbox Light", "peach",
     "a8695c b45a5a b0487a 8f3f71 9d0006 cc241d af3a03 b57614 79740e 427b58 458588 3f7f8f 076678 6a5f9e"
     " 3c3836 504945 665c54 7c6f64 928374 a89984 bdae93 d5c4a1 ebdbb2 fbf1c7 f2e5bc ebdbb2"),
    ("rose-pine-dawn", "Rosé Pine Dawn", "mauve",
     "d7827e c8767a b8689a 907aa9 b4637a a0475f e08a4a ea9d34 6a9a5c 56949f 5b97ad 3f7f98 286983 7f7ab8"
     " 575279 67628a 797593 8a85a0 9893a5 aaa5b5 cecacd dfdad9 f2e9e1 faf4ed f4ede8 ede5de"),
    ("everforest", "Everforest Light", "green",
     "c98a7a e07a76 df69ba a46cc2 f85552 d34e4b f57d26 dfa000 748600 35a77c 3aa5b8 3a94c5 3b7fc0 8b85c9"
     " 4a565d 5c6a72 6b787e 7d8a7f 939f91 a6b0a0 bdc3af e0dcc7 e6e2cc fdf6e3 f4f0d9 efebd4"),
    ("solarized", "Solarized Light", "blue",
     SOLAR_ACC_L + " 2f4a52 4a6168 6f8187 839496 93a1a1 a8b1ac c9c6b8 ddd8c6 eee8d5 fdf6e3 f5eedb eee8d5"),
    ("sakura", "Sakura", "pink",
     LATTE_ACC.replace("ea76cb", "c2489a") + " 4a3b45 5b4a56 6e5d69 806f7b 94838f a99aa5 c4b5bf d8c9d2 ead9e2 fff7fa fbeef3 f5e3eb"),
]

DARK = [
    ("mocha", "Catppuccin Mocha", "mauve",
     MOCHA_ACC + " cdd6f4 bac2de a6adc8 9399b2 7f849c 6c7086 585b70 45475a 313244 1e1e2e 181825 11111b"),
    ("macchiato", "Catppuccin Macchiato", "mauve",
     "f4dbd6 f0c6c6 f5bde6 c6a0f6 ed8796 ee99a0 f5a97f eed49f a6da95 8bd5ca 91d7e3 7dc4e4 8aadf4 b7bdf8"
     " cad3f5 b8c0e0 a5adcb 939ab7 8087a2 6e738d 5b6078 494d64 363a4f 24273a 1e2030 181926"),
    ("frappe", "Catppuccin Frappé", "mauve",
     "f2d5cf eebebe f4b8e4 ca9ee6 e78284 ea999c ef9f76 e5c890 a6d189 81c8be 99d1db 85c1dc 8caaee babbf1"
     " c6d0f5 b5bfe2 a5adce 949cbb 838ba7 737994 626880 51576d 414559 303446 292c3c 232634"),
    ("oled", "OLED", "mauve",
     MOCHA_ACC + " cdd6f4 bac2de a6adc8 9399b2 7f849c 6c7086 3a3a4c 2a2a38 1a1a24 000000 0a0a0f 000000"),
    ("nord", "Nord", "sky",
     "e5c4c0 d8a8a8 c895bf b48ead bf616a c27880 d08770 ebcb8b a3be8c 8fbcbb 88c0d0 81a1c1 5e81ac 9aa5ce"
     " eceff4 e5e9f0 d8dee9 b4bccc 9aa3b5 7b8598 4c566a 434c5e 3b4252 2e3440 292e39 242933"),
    ("dracula", "Dracula", "mauve",
     "f5d0d0 ffa3c4 ff79c6 bd93f9 ff5555 ff6e6e ffb86c f1fa8c 50fa7b 6ee7c8 8be9fd 79c0ff 8aa1ff c3b5ff"
     " f8f8f2 e6e6e0 c8c9d4 a5a9c4 8790b8 6272a4 565a72 4a4d63 44475a 282a36 21222c 191a21"),
    ("gruvbox", "Gruvbox", "yellow",
     "e8c7a7 f2a885 e396b0 d3869b fb4934 ea6962 fe8019 fabd2f b8bb26 8ec07c 89b482 7daea3 83a598 a89fc7"
     " ebdbb2 d5c4a1 bdae93 a89984 928374 7c6f64 665c54 504945 3c3836 282828 1d2021 161819"),
    ("tokyo-night", "Tokyo Night", "blue",
     "e9c3c9 f0a5b8 f4a6d7 bb9af7 f7768e db4b4b ff9e64 e0af68 9ece6a 73daca 7dcfff 2ac3de 7aa2f7 b4c2ff"
     " c0caf5 a9b1d6 9aa5ce 787c99 6b7089 565f89 414868 343a55 292e42 1a1b26 16161e 101014"),
    ("rose-pine", "Rosé Pine", "mauve",
     "ebbcba e8a8a6 f0a6ca c4a7e7 eb6f92 d8778c f2a97a f6c177 8fc8a0 7fb8c0 9ccfd8 5c9fb8 3e8fb0 b9b3ee"
     " e0def4 c8c5df 908caa 807c9a 6e6a86 5c5875 524f67 403d52 26233a 191724 151320 110f1a"),
    ("everforest", "Everforest", "green",
     "e8c4b0 e6a5a0 e0a0c0 d699b6 e67e80 d2747a e69875 dbbc7f a7c080 83c092 93c9c0 7fbbb3 6fa2c2 b5a6d6"
     " d3c6aa c5b99d 9da9a0 859289 7a8478 687168 4f585e 475258 3d484d 2d353b 272e33 232a2e"),
    ("kanagawa", "Kanagawa", "blue",
     "e6c8b8 d8a0a0 d27e99 957fb8 e46876 c34043 ffa066 e6c384 98bb6c 7aa89f 7fb4ca 6a9589 7e9cd8 9cabca"
     " dcd7ba c8c093 a6a69c 9a9a8f 727169 625e5a 54546d 363646 2a2a37 1f1f28 1a1a22 16161d"),
    ("solarized", "Solarized", "blue",
     SOLAR_ACC_D + " adbaba 93a1a1 7a8c8e 657b83 586e75 4a6068 2c4a52 1b3f49 073642 002b36 00252e 001f27"),
    ("one-dark", "One Dark", "blue",
     "d8b4a8 e59a9f e88fc8 c678dd e06c75 be5046 d19a66 e5c07b 98c379 56b6c2 73c9d8 4aa5d6 61afef a5a9f2"
     " abb2bf 9da5b4 8b93a1 7f848e 6b717d 5c6370 4b5263 3e4451 323842 282c34 21252b 1b1e23"),
    ("scrubs", "Scrubs", "teal",
     MOCHA_ACC + " d9ece9 bcd6d4 a3c2c1 85a9a9 6a9192 4f7a7b 2e5b5d 22494b 18383a 0f2526 0b1d1e 081617"),
    ("midnight", "Midnight Blue", "sapphire",
     MOCHA_ACC + " d6e0f5 bccaea a3b3d8 8798c0 6f80a8 596a92 34456b 293858 1f2c48 141d33 10182b 0b1222"),
    ("graphite", "Graphite", "blue",
     MOCHA_ACC + " e4e4e7 d4d4d8 b4b4bb 9a9aa3 818189 6b6b73 4f4f56 404046 323238 222226 1b1b1f 141417"),
]

RAINBOW = ["red", "peach", "yellow", "green", "teal", "sky", "sapphire",
           "blue", "lavender", "mauve", "pink", "flamingo", "maroon", "rosewater"]


def rgb(h):
    return f"{int(h[0:2], 16)}, {int(h[2:4], 16)}, {int(h[4:6], 16)}"


def flavor_block(selector, accent, hexes):
    vals = hexes.split()
    assert len(vals) == len(NAMES), (selector, len(vals))
    lines = [f"{selector} {{"]
    lines += [f"  --ctp-{n}: {rgb(v)};" for n, v in zip(NAMES, vals)]
    lines.append(f"  --ctp-signature: var(--ctp-{accent});")
    lines.append("}")
    return lines


def palette_css():
    out = ["/* ---------- 10 · Palettes (generated by build.py) ---------- */"]
    for i, (key, _label, acc, hexes) in enumerate(LIGHT):
        sel = "body.theme-light" if i == 0 else f"body.theme-light.pz-light-{key}"
        out += flavor_block(sel, acc, hexes)
    for i, (key, _label, acc, hexes) in enumerate(DARK):
        sel = "body.theme-dark" if i == 0 else f"body.theme-dark.pz-dark-{key}"
        out += flavor_block(sel, acc, hexes)
    out.append("body { --ctp-accent: var(--ctp-signature); }")
    for a in ACCENTS:
        out.append(f"body.pz-accent-{a} {{ --ctp-accent: var(--ctp-{a}); }}")
    return "\n".join(out) + "\n"


def options_yaml(items, indent=6):
    pad = " " * indent
    return "\n".join(f"{pad}- label: {label}\n{pad}  value: {value}" for label, value in items)


def settings_substitutions():
    return {
        "{{LIGHT_OPTIONS}}": options_yaml([(l, f"pz-light-{k}") for k, l, _, _ in LIGHT]),
        "{{DARK_OPTIONS}}": options_yaml([(l, f"pz-dark-{k}") for k, l, _, _ in DARK]),
        "{{ACCENT_OPTIONS}}": options_yaml([("Scheme default", "pz-accent-default")] +
                                           [(a.capitalize(), f"pz-accent-{a}") for a in ACCENTS]),
    }


# Alternate checkboxes: char -> (palette color, glyph, meaning)
CHECKBOXES = [
    ("/", "peach", "◐", "in progress"), ("-", "overlay1", "✕", "cancelled"),
    (">", "sky", "→", "forwarded"), ("<", "blue", "◷", "scheduled"),
    ("?", "yellow", "?", "question"), ("!", "red", "!", "important"),
    ("*", "yellow", "★", "star"), ('"', "overlay2", "❝", "quote"),
    ("l", "maroon", "⌖", "location"), ("b", "peach", "⚑", "bookmark"),
    ("i", "blue", "i", "info"), ("S", "green", "$", "savings"),
    ("I", "yellow", "✦", "idea"), ("p", "green", "+", "pro"),
    ("c", "red", "−", "con"), ("f", "red", "▲", "fire / hot"),
    ("k", "yellow", "⚷", "key"), ("w", "mauve", "♛", "win"),
    ("u", "green", "↑", "up"), ("d", "red", "↓", "down"),
    ("m", "teal", "℞", "medication given"), ("t", "sky", "⚗", "test / result pending"),
    ("r", "mauve", "↻", "review again"), ("a", "lavender", "@", "ask someone"),
    ("n", "flamingo", "✎", "note / chart it"), ("e", "red", "✚", "emergency"),
]

TAGS = {
    "teal": ["drug", "drugs", "med", "meds", "medication", "pharm", "pharmacology"],
    "red": ["disease", "dx", "condition", "pathology", "important", "urgent"],
    "peach": ["symptom", "symptoms", "sign", "signs"],
    "sky": ["lab", "labs", "investigation"],
    "flamingo": ["anatomy"],
    "green": ["physiology", "treatment", "tx"],
    "lavender": ["micro", "microbiology", "histology"],
    "yellow": ["highyield", "high-yield", "hy"],
    "pink": ["mnemonic", "recall", "journal", "diary", "personal"],
    "mauve": ["review", "revise"],
    "blue": ["todo", "question", "work", "meeting"],
    # everyday tags
    "sapphire": ["book", "books", "reading", "article", "paper", "research"],
    "rosewater": ["inbox", "wip", "draft"],
    "maroon": ["bug", "blocked"],
}
TAGS["yellow"] += ["idea", "ideas"]
TAGS["green"] += ["project", "projects", "goal", "done"]
TAGS["teal"] += ["code", "dev", "programming"]
TAGS["lavender"] += ["writing", "quote", "quotes"]


def css_str(s):
    return '"' + s.replace("\\", "\\\\").replace('"', '\\"') + '"'


def extras_css():
    out = ["/* ---------- 90 · Generated: checkboxes, tags, rainbow folders ---------- */"]
    on = "body:not(.pz-plain-checkboxes)"
    for ch, color, glyph, meaning in CHECKBOXES:
        sel = f"input.task-list-item-checkbox[data-task={css_str(ch)}]"
        out.append(f"/* [{ch}] {meaning} */")
        out.append(f"{on} {sel}:checked {{ background-color: rgb(var(--ctp-{color})); border-color: rgb(var(--ctp-{color})); }}")
        out.append(f"{on} {sel}:checked::before {{ content: {css_str(glyph)}; }}")

    out.append("/* semantic tags */")
    for color, names in TAGS.items():
        sels = []
        for n in names:
            sels += [f'a.tag[href="#{n}" i]', f'a.tag[href^="#{n}/" i]', f".cm-hashtag.cm-tag-{n}"]
        out.append("body:not(.pz-plain-tags) :is(" + ", ".join(sels) + ") {\n"
                   f"  --tag-color: rgb(var(--ctp-{color}));\n"
                   f"  --tag-color-hover: rgb(var(--ctp-{color}));\n"
                   f"  --tag-background: rgba(var(--ctp-{color}), 0.14);\n"
                   f"  --tag-background-hover: rgba(var(--ctp-{color}), 0.22);\n"
                   f"  --tag-border-color: rgba(var(--ctp-{color}), 0.25);\n}}")

    out.append("/* rainbow folders — by position among top-level folders */")
    n = len(RAINBOW)
    pos = "body:not(.pz-rainbow-depth):not(.pz-rainbow-off):not(.pz-rainbow-accent) .nav-files-container > div > .nav-folder"
    for i, c in enumerate(RAINBOW, 1):
        out.append(f"{pos}:nth-child({n}n+{i} of .nav-folder) {{ --pz-folder: var(--ctp-{c}); }}")
    out.append("/* rainbow folders — by depth (stable even when the tree is long / virtualised) */")
    sel = "body.pz-rainbow-depth .nav-files-container > div > .nav-folder"
    for c in RAINBOW[:8]:
        out.append(f"{sel} {{ --pz-folder: var(--ctp-{c}); }}")
        sel += " > .tree-item-children > .nav-folder"
    out.append("body.pz-rainbow-accent .nav-files-container .nav-folder { --pz-folder: var(--ctp-accent); }")
    return "\n".join(out) + "\n"


def minify(css):
    """Strip comments and whitespace. Keeps the Style Settings block (the plugin
    reads it from the CSS) and never touches quoted strings."""
    import re
    m = re.search(r"/\* @settings.*?\*/", css, re.S)
    settings = m.group(0) if m else ""
    css = css.replace(settings, "\x00SETTINGS\x00")
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    parts = re.split(r"(\"(?:\\.|[^\"\\])*\"|'(?:\\.|[^'\\])*')", css)
    for i in range(0, len(parts), 2):
        p = re.sub(r"\s+", " ", parts[i])
        p = re.sub(r"\s*([{};,>])\s*", r"\1", p)
        p = re.sub(r":\s+", ":", p)
        p = p.replace(";}", "}")
        parts[i] = p
    css = "".join(parts).strip().replace("\x00SETTINGS\x00", "\n" + settings + "\n")
    header = (f"/* {THEME_NAME} {VERSION} — https://github.com/br1ghtburn/prismatica — MIT License.\n"
              "   Palettes: Catppuccin (MIT) and other open color schemes. Readable source: src/ in the repository. */\n")
    return header + css + "\n"


def main():
    subs = settings_substitutions()
    parts = []
    for f in sorted(SRC.glob("*.css")):
        text = f.read_text(encoding="utf-8")
        for k, v in subs.items():
            text = text.replace(k, v)
        parts.append(text)
        if f.name.startswith("00"):
            parts.append(palette_css())
    parts.append(extras_css())
    css = "\n".join(parts)
    assert "{{" not in css, "unreplaced placeholder"
    full = len(css)
    css = minify(css)
    (DIST / "theme.css").write_text(css, encoding="utf-8")
    print(f"Minified {full:,} → {len(css):,} bytes")
    manifest = {"name": THEME_NAME, "version": VERSION, "minAppVersion": "1.5.0",
                "author": "br1ghtburn", "authorUrl": "https://github.com/br1ghtburn"}
    (DIST / "manifest.json").write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    print(f"Built theme.css ({len(css):,} bytes, {len(LIGHT)} light + {len(DARK)} dark schemes)")

    if "--install" in sys.argv:
        vault = pathlib.Path(sys.argv[sys.argv.index("--install") + 1])
        target = vault / ".obsidian" / "themes" / THEME_NAME
        target.mkdir(parents=True, exist_ok=True)
        for name in ("theme.css", "manifest.json"):
            shutil.copy2(DIST / name, target / name)
        print(f"Installed to {target}")


if __name__ == "__main__":
    main()
