"""Official Kannada "A VIJAY MELPAL PRODUCTION" end card (kannada/make_bulletin.py build_credit, with Vijay's photo
in the gold ring), loaded without make_bulletin's other imports. The photo (branding/vijay_ai_icon.png here) is cut
from the card in kannada/promo_ready.mp4, because the original file lives only on the Mac."""
import ast, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
KN = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
SRC = os.path.join(KN, "make_bulletin.py")
tree = ast.parse(open(SRC).read())
keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("build_credit", "back", "ease")]
_fc = {}
def font(kind, size):
    path = {"latr": "inter-latin-600-normal.ttf", "beb": "bebas-neue-latin-400-normal.ttf"}[kind]
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(os.path.join(KN, "fonts", path), size)
    return _fc[k]
g = dict(np=np, Image=Image, ImageDraw=ImageDraw, ImageFilter=ImageFilter, math=math, os=os, font=font,
         W=1920, H=1080, HERE=HERE)
exec(compile(ast.Module(body=keep, type_ignores=[]), SRC, "exec"), g)
credit_frame = g["build_credit"]()
