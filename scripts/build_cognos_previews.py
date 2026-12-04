"""Rebuild the green README previews from the original Cognos exports."""

from base64 import b64encode
from pathlib import Path
from xml.sax.saxutils import escape

from PIL import Image


IMAGES = Path(__file__).resolve().parents[1] / "Images"
EXPORTS = (
    ("Current_Technology.png", "current-cognos-purple.svg", "png", "Current technology usage"),
    ("Future_Technology.jpg", "future-cognos-purple.svg", "jpeg", "Future technology preferences"),
)


def build_preview(source, output, media_type, title):
    with Image.open(source) as original:
        width, height = original.size
    data = b64encode(source.read_bytes()).decode("ascii")
    output.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" '
        f'xmlns:xlink="http://www.w3.org/1999/xlink" '
        f'viewBox="0 0 {width} {height}" role="img">'
        f'<title>{escape(title)} — original Cognos dashboard in green</title>'
        '<defs><filter id="purple" x="0" y="0" width="100%" height="100%" '
        'color-interpolation-filters="sRGB">'
        '<feColorMatrix type="saturate" values="0"/><feComponentTransfer>'
        '<feFuncR type="table" tableValues="0 .10 .22 .57 1"/>'
        '<feFuncG type="table" tableValues="0 .29 .53 .77 1"/>'
        '<feFuncB type="table" tableValues="0 .16 .31 .59 1"/>'
        '</feComponentTransfer></filter></defs>'
        f'<image width="{width}" height="{height}" filter="url(#purple)" '
        f'xlink:href="data:image/{media_type};base64,{data}"/></svg>',
        encoding="utf-8",
    )


if __name__ == "__main__":
    for source_name, output_name, media_type, title in EXPORTS:
        build_preview(IMAGES / source_name, IMAGES / output_name, media_type, title)
