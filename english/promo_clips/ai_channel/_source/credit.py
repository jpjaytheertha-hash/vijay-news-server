"""Official end card from the English channel's make_bulletin.py (build_credit), loaded without its other imports."""
import ast, math, os
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "make_bulletin.py")
FD = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "fonts")
tree = ast.parse(open(SRC).read())
keep = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in ("build_credit", "back", "ease")]
_fc = {}
def font(kind, size):
    path = {"latr": "inter-latin-600-normal.ttf", "beb": "bebas-neue-latin-400-normal.ttf"}[kind]
    k = (path, size)
    if k not in _fc: _fc[k] = ImageFont.truetype(os.path.join(FD, path), size)
    return _fc[k]
g = dict(np=np, Image=Image, ImageDraw=ImageDraw, ImageFilter=ImageFilter, math=math, font=font, W=1920, H=1080)
exec(compile(ast.Module(body=keep, type_ignores=[]), SRC, "exec"), g)
credit_frame = g["build_credit"]()
