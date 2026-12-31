# Basileous for Thunderbird

> Dark and light themes for Thunderbird in the Basileous palette — sharp, angular, no nonsense.

| Dark | Light |
|------|-------|
| ![Basileous Dark](docs/preview-dark.png) | ![Basileous Light](docs/preview-light.png) |

_The images above are illustrations of the palette applied to the Thunderbird UI, not screenshots._

## Install

Download the `.xpi` for the variant you want from [`releases/`](releases/), then in Thunderbird open **Add-ons and Themes → ⚙ → Install Add-on From File…**. Requires Thunderbird 115 or newer.

More options are in [INSTALL.md](INSTALL.md).

## What it covers

Tabs, toolbars, the search field, the folder and message lists, menus and popups. Thunderbird themes cannot recolour the text of the emails you read or write, or change shapes such as rounded corners.

## Palette

| | Dark | Light |
|---|---|---|
| Accent (blood) | `#ff4d6d` | `#d6234a` |
| Selection (oxblood) | `#3f1820` | `#f2d0d6` |
| Background (stain / stained cream) | `#150c0d` | `#f8f3f3` |
| Foreground | `#eee6e8` | `#1c1415` |
| Muted | `#958a8c` | `#6f6466` |

The colours come from [basileous-palette](https://github.com/basileoustheme/basileous-palette). See the rest of the line at [basileous.com](https://basileous.com).

## Repository layout

```
Addon/dark/        Basileous Dark — manifest.json + icons
Addon/light/       Basileous Light — manifest.json + icons
releases/          Packaged .xpi builds
scripts/build.py   Checks both manifests and builds the .xpi files
docs/              Preview images and website copy
```

## Contributing

Issues and pull requests are welcome. Colours live in each `manifest.json` under `theme.colors`. Keep both variants in step, bump `version`, and run `python3 scripts/build.py` before you open a pull request.

## Team

- [afterdamage](https://github.com/afterdamage) — author and maintainer

## License

[MIT](LICENSE)
