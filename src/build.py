import re,base64,pathlib
d=pathlib.Path(__file__).parent
p=(d/'page.html').read_text().replace('/*FONTS*/',(d/'fonts.css').read_text())
# il contract vuole <title> nei primi 8KB: sta gia' prima dei font
p=re.sub(r'\{\{([\w-]+)\}\}',lambda m:'data:image/jpeg;base64,'+base64.b64encode((d/(m[1]+'.jpg')).read_bytes()).decode(),p)
(d/'artifact.html').write_text(p)
(d.parent/'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'+p.replace('<main>','</head><body><main>',1)+'</body></html>')
