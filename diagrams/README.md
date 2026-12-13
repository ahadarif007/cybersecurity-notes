# Diagrams

The figures in the main [README](../README.md) and the `notes/` pages, drawn with the [diagram-design](https://github.com/cathrynlavery/diagram-design) skill (default skin), installed in `~/.claude/skills/diagram-design`.

| Folder | Contents |
|---|---|
| `*.svg` | Exported figures embedded in the Markdown pages (system fonts, so they render the same everywhere) |
| `src/*.html` | Source diagrams: one self-contained HTML + SVG file each; open in a browser |
| `build/` | `diagrams.py` defines every diagram; `dd.py` holds the shared drawing helpers |

## Rebuild after an edit

```bash
cd diagrams/build && python3 -I diagrams.py
```

```bash
cd ~/.claude/skills/diagram-design && for f in ~/Desktop/CY/diagrams/src/*.html; do python3 scripts/self_check.py "$f" && python3 scripts/verify_geometry.py "$f" && python3 scripts/export_svg.py "$f" ~/Desktop/CY/diagrams/$(basename "$f" .html).svg --system-fonts; done
```

After exporting, add `width` and `height` to each SVG's root tag (equal to its viewBox) so Markdown viewers show it at the right size.
