from PIL import ImageFont
def load(path, size, wght=None, wdth=None, slnt=None):
    f = ImageFont.truetype(path, size, layout_engine=ImageFont.Layout.RAQM)
    try:
        axes = f.get_variation_axes()
    except Exception:
        return f
    vals = []
    for a in axes:
        n = a.get('name', b'')
        n = n.decode() if isinstance(n, bytes) else str(n)
        v = a['default']
        if n.lower().startswith('weight') and wght is not None: v = wght if wght != 'max' else a['maximum']
        if n.lower().startswith('width') and wdth is not None: v = wdth
        if n.lower().startswith('slant') and slnt is not None: v = slnt
        vals.append(v)
    f.set_variation_by_axes(vals)
    return f
