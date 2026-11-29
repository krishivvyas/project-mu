r"""Generate Project Mu's replacements for Chromium's logo and icon files.

Everything under branding/src/ mirrors a path in the Chromium checkout and is
copied over it by `build.py gen`, so the app icon, window icon, taskbar tiles
and in-browser logos are Mu's in every build (no post-build resource editing).

Run on Windows after changing the art (needs Pillow and the Yu fonts), then
commit the output: `python branding/make_branding.py C:\mu-build\src` (the
Chromium checkout is only read, to recolour its internal-page tab icons).
"""
import shutil
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "installer"))
import make_art  # noqa: E402  (shared seal drawing)

THEME = HERE / "src" / "chrome" / "app" / "theme"
CHROMIUM = THEME / "chromium"


def logo(size: int) -> Image.Image:
    return make_art.icon_frame(size, make_art.INKAN + (255,), make_art.WASHI + (255,))


def logo_name(scale: int, text_color, scale_to: tuple[int, int] | None = None) -> Image.Image:
    """Seal + "Project Mu" wordmark, the size of Chromium's product_logo_name_22
    (97 x 22 per scale), or exactly scale_to=(width, height) pixels."""
    if scale_to:
        W, H = scale_to
        unit = H / 22
    else:
        W, H = 97 * scale, 22 * scale
        unit = scale
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    im.alpha_composite(logo(H), (0, 0))
    d = ImageDraw.Draw(im)
    font = ImageFont.truetype(make_art.SERIF, round(13 * unit))
    d.text((H + round(4 * unit), H / 2), "Project Mu", font=font, fill=text_color, anchor="lm")
    return im


# Chromium's internal-page tab icons drawn in Google blue; Mu draws them in
# washi grey (same shapes: only the colour changes, alpha is kept). Paths are
# relative to the Chromium src folder (and to branding/src).
BLUE_FAVICONS = (
    [f"chrome/app/theme/{d}/common/favicon_{n}.png"
     for d in ("default_100_percent", "default_200_percent")
     for n in ("bookmarks", "downloads", "management", "plugins", "settings")]
    + [f"components/resources/{d}/{n}"
       for d in ("default_100_percent", "default_200_percent", "default_300_percent")
       for n in ("favicon_history.png", "flags_ui/favicon_flags.png")]
    + [f"extensions/browser/resources/{d}/favicon_extensions.png"
       for d in ("default_100_percent", "default_200_percent")]
)
# Chromium's logo as a tab icon (e.g. chrome://version): Mu's seal instead.
PRODUCT_FAVICONS = {
    "components/resources/default_100_percent/chromium/favicon_product.png": 16,
    "components/resources/default_200_percent/chromium/favicon_product.png": 32,
}


def recolor_favicons(chromium_src: Path) -> None:
    out_root = HERE / "src"
    for rel in BLUE_FAVICONS:
        alpha = Image.open(chromium_src / rel).convert("RGBA").getchannel("A")
        im = Image.new("RGBA", alpha.size, make_art.WASHI + (255,))
        im.putalpha(alpha)
        (out_root / rel).parent.mkdir(parents=True, exist_ok=True)
        im.save(out_root / rel)
    for rel, size in PRODUCT_FAVICONS.items():
        (out_root / rel).parent.mkdir(parents=True, exist_ok=True)
        logo(size).save(out_root / rel)


# --- Android ---------------------------------------------------------------
# Android takes its icon, name and logos from resource folders, not from
# chrome/app/theme. Density buckets: Android scale factor per folder.
DENSITIES = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
ANDROID_RES = HERE / "src" / "chrome" / "android" / "java"
ANDROID_STYLES = HERE / "src" / "components" / "browser_ui" / "styles" / "android" / "java" / "res_chromium"


def glyph(size: int, color, scale: float) -> Image.Image:
    """無 alone on a transparent square, `scale` of the square tall."""
    ss = 4
    S = size * ss
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    font = ImageFont.truetype(make_art.MINCHO, round(S * scale))
    ImageDraw.Draw(im).text((S / 2, S / 2 + S * 0.01), "無", font=font, fill=color, anchor="mm")
    return im.resize((size, size), Image.LANCZOS)


def glyph_path(box: float, origin_x: float, origin_y: float) -> str:
    """Vector path data for 無 (the Yu Mincho glyph), fitted into a box x box
    square whose top-left corner is (origin_x, origin_y)."""
    from fontTools.pens.svgPathPen import SVGPathPen
    from fontTools.pens.transformPen import TransformPen
    from fontTools.pens.boundsPen import BoundsPen
    from fontTools.ttLib import TTFont

    font = TTFont(make_art.MINCHO)
    glyphs = font.getGlyphSet()
    name = font.getBestCmap()[ord("無")]
    bounds = BoundsPen(glyphs)
    glyphs[name].draw(bounds)
    x0, y0, x1, y1 = bounds.bounds
    k = box / max(x1 - x0, y1 - y0)
    dx = origin_x + (box - (x1 - x0) * k) / 2 - x0 * k
    dy = origin_y + (box - (y1 - y0) * k) / 2 + y1 * k  # font y points up
    svg = SVGPathPen(glyphs, ntos=lambda v: f"{v:.2f}".rstrip("0").rstrip("."))
    glyphs[name].draw(TransformPen(svg, (k, 0, 0, -k, dx, dy)))
    return svg.getCommands()


def glyph_vector() -> str:
    """themed_app_icon.xml: 無 as a vector path for Android's monochrome
    (themed) launcher icons, inside the 36x36 safe square of a 90x90 icon
    (leaving 1 unit of it free)."""
    return ('<?xml version="1.0" encoding="utf-8"?>\n'
            "<!-- Project Mu: 無 for Android's themed (monochrome) launcher icon.\n"
            "     Generated by branding/make_branding.py. -->\n"
            '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n'
            '    android:width="90dp"\n    android:height="90dp"\n'
            '    android:viewportWidth="90"\n    android:viewportHeight="90">\n'
            f'    <path\n        android:pathData="{glyph_path(34.0, 28.0, 28.0)}"\n'
            '        android:fillColor="#000000"/>\n</vector>\n')


def ntp_mark_vector() -> str:
    """The New Tab page mark (installer/mu-newtab): a faint ensō with 無 in
    washi inside it, in the 200 x 200 box newtab.css draws it in. Android
    shows it where the search engine's logo would be; the colours follow the
    light / dark theme."""
    return ('<?xml version="1.0" encoding="utf-8"?>\n'
            "<!-- Project Mu: the New Tab page mark, ensō and 無, drawn where the\n"
            "     search engine logo would be. Generated by branding/make_branding.py. -->\n"
            '<vector xmlns:android="http://schemas.android.com/apk/res/android"\n'
            '    android:width="48dp"\n    android:height="48dp"\n'
            '    android:viewportWidth="200"\n    android:viewportHeight="200">\n'
            '    <path\n'
            '        android:pathData="M150,42 A72,72 0 1,0 172,96"\n'
            '        android:strokeColor="@color/default_text_color_baseline"\n'
            '        android:strokeAlpha="0.16"\n'
            '        android:strokeWidth="5"\n'
            '        android:strokeLineCap="round"/>\n'
            f'    <path\n        android:pathData="{glyph_path(70.0, 65.0, 65.0)}"\n'
            '        android:fillColor="@color/default_text_color_baseline"\n'
            '        android:fillAlpha="0.9"/>\n</vector>\n')


ADAPTIVE_ICON = """<?xml version="1.0" encoding="utf-8"?>
<!-- Project Mu: inkan-red seal background with a washi 無 on top, for both
     the square and the round launcher icon. -->
<adaptive-icon xmlns:android="http://schemas.android.com/apk/res/android" >
    <background android:drawable="@mipmap/layered_app_icon_background"/>
    <foreground android:drawable="@mipmap/layered_app_icon"/>
    <monochrome android:drawable="@drawable/themed_app_icon"/>
</adaptive-icon>
"""

CHANNEL_CONSTANTS = """<?xml version="1.0" encoding="utf-8"?>
<!--
Copyright 2015 The Chromium Authors
Use of this source code is governed by a BSD-style license that can be
found in the LICENSE file.
-->

<!-- Project Mu: the app's name on the home screen, in the app list and in
     Android's settings. -->
<resources xmlns:android="http://schemas.android.com/apk/res/android">
    <!-- The application name displayed to the user. -->
    <string name="app_name" translatable="false">Project Mu</string>
    <string name="bookmark_widget_title" translatable="false">Project Mu bookmarks</string>
    <string name="search_widget_title" translatable="false">Project Mu search</string>
    <string name="quick_action_search_widget_title" translatable="false">Project Mu quick action search</string>
</resources>
"""


def android_branding() -> None:
    red, washi = make_art.INKAN + (255,), make_art.WASHI + (255,)
    base = ANDROID_RES / "res_chromium_base"
    for folder, f in DENSITIES.items():
        mipmap = base / f"mipmap-{folder}"
        mipmap.mkdir(parents=True, exist_ok=True)
        # Legacy launcher icon (48dp), for launchers without adaptive icons.
        logo(round(48 * f)).save(mipmap / "app_icon.png")
        # Adaptive icon layers (108dp): the launcher masks them into its own
        # shape, so the red fills the whole layer and 無 stays in the
        # middle 66dp that every mask keeps.
        n = round(108 * f)
        Image.new("RGBA", (n, n), red).save(mipmap / "layered_app_icon_background.png")
        glyph(n, washi, 0.40).save(mipmap / "layered_app_icon.png")
        # First-run / sign-in logo (130dp) and the "Project Mu" wordmark
        # (103 x 21dp) on Android's own screens.
        drawable = ANDROID_STYLES / f"drawable-{folder}"
        drawable.mkdir(parents=True, exist_ok=True)
        logo(round(130 * f)).save(drawable / "fre_product_logo.png")
        logo_name(1, (32, 33, 36, 255), scale_to=(round(103 * f), round(21 * f))).save(
            drawable / "product_logo_name.png")
    (base / "drawable").mkdir(parents=True, exist_ok=True)
    (base / "drawable" / "themed_app_icon.xml").write_text(glyph_vector(), encoding="utf-8", newline="\n")
    (base / "values").mkdir(parents=True, exist_ok=True)
    (base / "values" / "channel_constants.xml").write_text(CHANNEL_CONSTANTS, encoding="utf-8", newline="\n")
    # New Tab page mark, in place of the search engine logo (patch 0021).
    logo_res = HERE / "src" / "chrome" / "browser" / "ui" / "android" / "logo" / "java" / "res" / "drawable"
    logo_res.mkdir(parents=True, exist_ok=True)
    (logo_res / "ic_google_logo.xml").write_text(ntp_mark_vector(), encoding="utf-8", newline="\n")
    # Both launcher icons use the same two layers, so mipmap-nodpi's
    # transparent layered_app_icon_foreground.xml is left unused as it is.
    res_base = ANDROID_RES / "res_base" / "drawable"
    res_base.mkdir(parents=True, exist_ok=True)
    for name in ("ic_launcher.xml", "ic_launcher_round.xml"):
        (res_base / name).write_text(ADAPTIVE_ICON, encoding="utf-8", newline="\n")


def main() -> None:
    (CHROMIUM / "win" / "tiles").mkdir(parents=True, exist_ok=True)
    # Windows icons inside chrome.exe and chrome.dll (app, window, taskbar).
    make_art.write_ico(CHROMIUM / "win" / "chromium.ico", make_art.INKAN + (255,), make_art.WASHI + (255,))
    shutil.copyfile(CHROMIUM / "win" / "chromium.ico", CHROMIUM / "win" / "app_list.ico")
    make_art.write_ico(CHROMIUM / "win" / "incognito.ico", make_art.SUMI + (255,),
                       make_art.WASHI + (255,), border=make_art.INKAN + (255,))
    # Start menu tiles.
    logo(600).save(CHROMIUM / "win" / "tiles" / "Logo.png")
    logo(176).save(CHROMIUM / "win" / "tiles" / "SmallLogo.png")
    # Product logos used across the UI (About page, profile menu, dialogs).
    for s in (16, 24, 48, 64, 128, 256):
        logo(s).save(CHROMIUM / f"product_logo_{s}.png")
    for scale, folder in ((1, "default_100_percent"), (2, "default_200_percent")):
        out = THEME / folder / "chromium"
        out.mkdir(parents=True, exist_ok=True)
        for s in (16, 32):
            logo(s * scale).save(out / f"product_logo_{s}.png")
        logo_name(scale, (32, 33, 36, 255)).save(out / "product_logo_name_22.png")
        logo_name(scale, (255, 255, 255, 255)).save(out / "product_logo_name_22_white.png")
    android_branding()
    # Recolouring needs Chromium's originals: pass the checkout's src folder.
    if len(sys.argv) > 1:
        recolor_favicons(Path(sys.argv[1]))
    else:
        print("no Chromium src given: tab icons for internal pages left as they are")
    print("branding written to", HERE / "src")


if __name__ == "__main__":
    main()
