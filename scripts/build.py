#!/usr/bin/env python3
"""Check both manifests and package them as releases/*.xpi (standard library only)."""
import json, re, sys, zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Colour keys Thunderbird uses (webextension-api.thunderbird.net, ThemeType)
KEYS = set("""button_background_active button_background_hover frame frame_inactive icons
icons_attention popup popup_border popup_highlight popup_highlight_text popup_text sidebar
sidebar_border sidebar_highlight sidebar_highlight_border sidebar_highlight_text sidebar_text
tab_background_separator tab_background_text tab_line tab_loading tab_selected tab_text toolbar
toolbar_bottom_separator toolbar_field toolbar_field_border toolbar_field_border_focus
toolbar_field_focus toolbar_field_highlight toolbar_field_highlight_text toolbar_field_text
toolbar_field_text_focus toolbar_text toolbar_top_separator toolbar_vertical_separator""".split())
# (text, background) pairs that must stay readable: WCAG AA, 4.5:1
PAIRS = [("tab_background_text", "frame"), ("tab_background_text", "frame_inactive"),
         ("tab_text", "tab_selected"), ("toolbar_text", "toolbar"), ("toolbar_text", "frame"),
         ("icons", "toolbar"), ("icons", "button_background_hover"), ("icons", "button_background_active"),
         ("toolbar_field_text", "toolbar_field"), ("toolbar_field_text_focus", "toolbar_field_focus"),
         ("toolbar_field_highlight_text", "toolbar_field_highlight"), ("popup_text", "popup"),
         ("popup_highlight_text", "popup_highlight"), ("sidebar_text", "sidebar"),
         ("sidebar_highlight_text", "sidebar_highlight")]

def lum(h):
    c = [int(h[i:i+2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= .03928 else ((x + .055) / 1.055) ** 2.4 for x in c]
    return .2126 * c[0] + .7152 * c[1] + .0722 * c[2]

def ratio(a, b):
    hi, lo = sorted((lum(a), lum(b)), reverse=True)
    return (hi + .05) / (lo + .05)

errors = []
for variant in ("dark", "light"):
    src = ROOT / "Addon" / variant
    m = json.loads((src / "manifest.json").read_text())
    c = m["theme"]["colors"]
    errors += [f"{variant}: unsupported key {k}" for k in c.keys() - KEYS]
    errors += [f"{variant}: missing key {k}" for k in KEYS - c.keys()]
    errors += [f"{variant}: bad colour {k}={v}" for k, v in c.items() if not re.fullmatch(r"#[0-9a-f]{6}", v)]
    errors += [f"{variant}: missing file {p}" for p in m["icons"].values() if not (src / p).is_file()]
    if errors:
        continue
    worst = min((ratio(c[a], c[b]), a, b) for a, b in PAIRS)
    if worst[0] < 4.5:
        errors.append(f"{variant}: low contrast {worst}")
        continue
    out = ROOT / "releases" / f"basileous-{variant}-thunderbird-{m['version']}.xpi"
    out.parent.mkdir(exist_ok=True)
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(p for p in src.rglob("*") if p.is_file() and not p.name.startswith(".")):
            z.write(f, f.relative_to(src).as_posix())
    print(f"{out.name}: ok, lowest contrast {worst[0]:.1f}:1 ({worst[1]} on {worst[2]})")
if errors:
    sys.exit("\n".join(errors))
