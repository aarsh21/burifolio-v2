#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["fonttools[woff]>=4.68", "brotli>=1.1"]
# ///
"""Regenerate the self-hosted Geist Mono subsets.

Run by hand, not during the build:

    ./scripts/subset_fonts.py
    # or: uv run --script scripts/subset_fonts.py

Rerun this when any of the following changes:
  * page content gains a non-ASCII character (the script scans src/ for used
    characters and adds anything the font can draw to the extended file),
  * the Geist Mono version changes (update FONT_URL/FONT_SHA256 below),
  * rendered font weights change (update WGHT_MIN/WGHT_MAX below; the current
    content renders 400/500/600/700 only),
  * rendered OpenType features change (update LAYOUT_FEATURES below).

The generated files are committed:
  static/fonts/geist-mono-core.woff2   (preloaded; ASCII + common punctuation)
  static/fonts/geist-mono-ext.woff2    (behind unicode-range; Latin-1 + Latin Ext-A)
  static/fonts/OFL.txt                 (SIL OFL 1.1 copy for redistribution)
  src/routes/fonts.css                 (@font-face declarations)

The core and extended files are disjoint subsets of the same variable font, so
the browser can use both as one family without a metric or fallback-face seam.
"""

from __future__ import annotations

import argparse
import hashlib
import shutil
import subprocess
import sys
import urllib.request
from pathlib import Path

from fontTools import subset
from fontTools.ttLib import TTFont
from fontTools.varLib import instancer

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "src"
FONT_DIR = ROOT / "static" / "fonts"
CSS_FILE = ROOT / "src" / "routes" / "fonts.css"
CACHE_DIR = Path.home() / ".cache" / "burifolio-fonts"
OFL_SOURCE = ROOT / "node_modules" / "@fontsource-variable" / "geist-mono" / "LICENSE"

# Pinned to google/fonts commit 9e25e2ba265e5298f70f6182dd4e8a3ebf1b9123.
FONT_URL = (
    "https://raw.githubusercontent.com/google/fonts/"
    "9e25e2ba265e5298f70f6182dd4e8a3ebf1b9123/ofl/geistmono/GeistMono%5Bwght%5D.ttf"
)
FONT_SHA256 = "d00e590b8eb3a59acc329b2d044fd143ae935090b7da33199ebee27cc7de8196"

# Only these weights render on the site today: body 400, prose blockquote 500,
# strong/prose headings 600, font-bold/h2 700. Keep the range variable.
WGHT_MIN, WGHT_MAX = 400, 700

# Default-enabled features only. No kern/liga exist in this font. The remaining
# GSUB features (aalt, case, dnom, frac, numr, ordn, sinf, ss01-ss11, subs, sups)
# are opt-in and are never enabled by the site's CSS.
LAYOUT_FEATURES = ["ccmp", "locl", "mark", "mkmk"]

# Core: printable ASCII plus the punctuation the site renders commonly,
# including the quotes produced by Tailwind Typography's open-quote/close-quote.
CORE_PUNCTUATION = {
    0x00B7,  # · middot
    0x2013,  # – en dash
    0x2014,  # — em dash
    0x2018,  # ‘
    0x2019,  # ’
    0x201A,  # ‚
    0x201B,  # ‛
    0x201C,  # “
    0x201D,  # ”
    0x2022,  # • bullet (also ul markers)
    0x2026,  # … ellipsis
    0x2191,  # ↑
    0x2193,  # ↓
}

SCAN_SUFFIXES = {".svelte", ".svx", ".ts", ".js", ".css", ".html"}


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            digest.update(chunk)
    return digest.hexdigest()


def source_font() -> Path:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    cached = CACHE_DIR / "GeistMono[wght].ttf"
    if not cached.exists() or sha256(cached) != FONT_SHA256:
        print(f"downloading {FONT_URL}")
        with urllib.request.urlopen(FONT_URL) as response:
            cached.write_bytes(response.read())
    actual = sha256(cached)
    if actual != FONT_SHA256:
        raise SystemExit(
            f"source font checksum mismatch:\n  expected {FONT_SHA256}\n  actual   {actual}\n"
            "Update FONT_URL/FONT_SHA256 deliberately if the font version changed."
        )
    return cached


def used_codepoints() -> set[int]:
    codepoints: set[int] = set()
    for path in SRC.rglob("*"):
        if path.suffix not in SCAN_SUFFIXES or not path.is_file():
            continue
        codepoints.update(ord(ch) for ch in path.read_text(encoding="utf-8") if ord(ch) > 0x7F)
    return codepoints


def ranges(codepoints: set[int]) -> list[tuple[int, int]]:
    ordered = sorted(codepoints)
    if not ordered:
        return []
    out: list[tuple[int, int]] = []
    start = prev = ordered[0]
    for cp in ordered[1:]:
        if cp == prev + 1:
            prev = cp
            continue
        out.append((start, prev))
        start = prev = cp
    out.append((start, prev))
    return out


def unicode_range(codepoints: set[int]) -> str:
    parts = []
    for start, end in ranges(codepoints):
        parts.append(f"U+{start:04X}" if start == end else f"U+{start:04X}-{end:04X}")
    return ", ".join(parts)


def instance_and_subset(
    source: Path,
    codepoints: set[int],
    drop_hinting: bool,
    clamp_axis: bool,
    out: Path,
) -> None:
    font = TTFont(source)

    options = subset.Options()
    options.layout_features = LAYOUT_FEATURES
    options.hinting = not drop_hinting
    options.name_IDs = ["*"]
    options.name_legacy = True
    options.notdef_outline = True
    options.recommended_glyphs = True
    options.drop_tables.append("DSIG")

    # Subset before instancing: fontTools 4.68's gvar subsetter trips over the
    # sparse variation map that instancer produces when the axis is limited.
    subsetter = subset.Subsetter(options=options)
    subsetter.populate(unicodes=codepoints)
    subsetter.subset(font)

    if clamp_axis:
        font = instancer.instantiateVariableFont(
            font,
            {"wght": (WGHT_MIN, WGHT_MAX)},
            inplace=False,
            updateFontNames=False,
        )

    if drop_hinting:
        # fontTools' hinting=False drops fpgm/prep/cvt but keeps gasp.
        for table in ("fpgm", "prep", "cvt ", "gasp"):
            if table in font:
                del font[table]

    font.flavor = "woff2"
    out.parent.mkdir(parents=True, exist_ok=True)
    # Keep the source timestamp so reruns produce byte-identical files.
    font.recalcTimestamp = False
    font.save(out)


def verify(path: Path, expected: set[int], drop_hinting: bool, clamp_axis: bool) -> dict:
    font = TTFont(path)
    cmap = set(font.getBestCmap())
    if cmap != expected:
        raise SystemExit(
            f"{path.name}: cmap mismatch\n  missing: {sorted(expected - cmap)}\n"
            f"  extra:   {sorted(cmap - expected)}"
        )
    axes = [(a.axisTag, a.minValue, a.defaultValue, a.maxValue) for a in font["fvar"].axes]
    wanted = [("wght", float(WGHT_MIN), 400.0, float(WGHT_MAX))] if clamp_axis else [
        ("wght", 100.0, 400.0, 900.0)
    ]
    if axes != wanted:
        raise SystemExit(f"{path.name}: unexpected fvar axes {axes}")
    features = {}
    for table in ("GSUB", "GPOS"):
        if table in font:
            features[table] = sorted({r.FeatureTag for r in font[table].table.FeatureList.FeatureRecord})
    hint_tables = [t for t in ("fpgm", "prep", "cvt ", "gasp") if t in font]
    if drop_hinting and hint_tables:
        raise SystemExit(f"{path.name}: hinting tables survived: {hint_tables}")
    return {
        "file": path.name,
        "bytes": path.stat().st_size,
        "glyphs": len(font.getGlyphOrder()),
        "cmap": len(cmap),
        "axes": axes,
        "features": features,
        "hinting": hint_tables,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--keep-hinting",
        action="store_true",
        help="keep prep/gasp (use if dropping hinting changes pixels)",
    )
    parser.add_argument(
        "--clamp-axis",
        action="store_true",
        help=(
            "limit the wght axis to 400:700 in the binary. Off by default because "
            "the instancer's delta rounding changes rendered pixels at weights 500-700; "
            "the CSS font-weight descriptor still limits the used range."
        ),
    )
    args = parser.parse_args()
    drop_hinting = not args.keep_hinting
    clamp_axis = args.clamp_axis

    source = source_font()
    font = TTFont(source)
    full_cmap = set(font.getBestCmap())

    core = {cp for cp in range(0x20, 0x7F) if cp in full_cmap}
    core |= {cp for cp in CORE_PUNCTUATION if cp in full_cmap}

    extended = {cp for cp in range(0xA0, 0x100) if cp in full_cmap and cp not in core}
    extended |= {cp for cp in range(0x100, 0x180) if cp in full_cmap and cp not in core}
    used = used_codepoints()
    extended |= {cp for cp in used if cp in full_cmap and cp not in core}

    overlap = core & extended
    if overlap:
        raise SystemExit(f"core/extended overlap: {sorted(overlap)}")

    skipped = sorted(cp for cp in used if cp not in full_cmap)
    if skipped:
        print(
            "used characters absent from the font (left to system fallback): "
            + ", ".join(f"U+{cp:04X}" for cp in skipped)
        )

    FONT_DIR.mkdir(parents=True, exist_ok=True)
    core_path = FONT_DIR / "geist-mono-core.woff2"
    ext_path = FONT_DIR / "geist-mono-ext.woff2"
    instance_and_subset(source, core, drop_hinting, clamp_axis, core_path)
    instance_and_subset(source, extended, drop_hinting, clamp_axis, ext_path)

    core_info = verify(core_path, core, drop_hinting, clamp_axis)
    ext_info = verify(ext_path, extended, drop_hinting, clamp_axis)

    if not OFL_SOURCE.exists():
        raise SystemExit(f"missing license source: {OFL_SOURCE}")
    shutil.copyfile(OFL_SOURCE, FONT_DIR / "OFL.txt")

    CSS_FILE.write_text(
        "/* Generated by scripts/subset_fonts.py - do not edit by hand.\n"
        " * Rerun when content adds characters, the Geist Mono version changes,\n"
        " * or rendered font weights/features change:\n"
        " *   ./scripts/subset_fonts.py\n"
        " * Core is preloaded from src/app.html; extended loads only when a\n"
        " * rendered character falls inside its unicode-range.\n"
        " */\n"
        "@font-face {\n"
        "\tfont-family: 'Geist Mono Variable';\n"
        "\tfont-style: normal;\n"
        "\tfont-display: swap;\n"
        f"\tfont-weight: {WGHT_MIN} {WGHT_MAX};\n"
        "\tsrc: url('/fonts/geist-mono-core.woff2') format('woff2-variations');\n"
        f"\tunicode-range: {unicode_range(core)};\n"
        "}\n\n"
        "@font-face {\n"
        "\tfont-family: 'Geist Mono Variable';\n"
        "\tfont-style: normal;\n"
        "\tfont-display: swap;\n"
        f"\tfont-weight: {WGHT_MIN} {WGHT_MAX};\n"
        "\tsrc: url('/fonts/geist-mono-ext.woff2') format('woff2-variations');\n"
        f"\tunicode-range: {unicode_range(extended)};\n"
        "}\n",
        encoding="utf-8",
    )

    # Keep the generated stylesheet lint-clean without adding a build step.
    prettier = ROOT / "node_modules" / ".bin" / "prettier"
    if prettier.exists():
        subprocess.run([str(prettier), "--write", str(CSS_FILE)], check=False)

    print(f"hinting: {'kept' if not drop_hinting else 'dropped'}")
    print(
        "wght axis: "
        + (
            f"binary clamped to {WGHT_MIN}:{WGHT_MAX}"
            if clamp_axis
            else "binary keeps 100:900; CSS font-weight limits use to 400:700"
        )
    )
    for info in (core_info, ext_info):
        print(info)
    print(f"core unicode-range: {unicode_range(core)}")
    print(f"extended unicode-range: {unicode_range(extended)}")
    print(f"wrote {CSS_FILE.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
