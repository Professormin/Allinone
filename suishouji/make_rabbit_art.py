# -*- coding: utf-8 -*-
"""把 assets/*.png（兔子表情，文件名 01_idle.png 这样）缩小、转 base64，写成 rabbit_art.py。要 Pillow。"""
import base64, io
from pathlib import Path
from PIL import Image

D = Path(__file__).resolve().parent
out = ['# -*- coding: utf-8 -*-', '"""随手记的兔子表情（小 PNG，base64 内嵌，打包成单个 exe 也带着）。', '由 assets/*.png 生成：改图后重跑 make_rabbit_art.py。"""', 'ART = {']
for f in sorted((D / 'assets').glob('*.png')):
    name = f.stem.split('_', 1)[1]
    for tag, hgt in (('', 72), ('_s', 46)):
        im = Image.open(f).convert('RGBA')
        im.thumbnail((hgt * 2, hgt), Image.Resampling.LANCZOS)
        b = io.BytesIO()
        im.save(b, 'PNG', optimize=True)
        out.append(f'    "{name}{tag}": "{base64.b64encode(b.getvalue()).decode()}",')
out.append('}')
(D / 'rabbit_art.py').write_text('\n'.join(out) + '\n', encoding='utf-8')
print('写好 rabbit_art.py')
