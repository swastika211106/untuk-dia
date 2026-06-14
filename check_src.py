import os, re
files = ['index.html', 'model 2.html', 'Elegance portfolio.html']
for f in files:
    if not os.path.exists(f): continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    srcs = re.findall(r'src="([^"]+)"', content)
    for src in srcs:
        if not src.startswith('http') and not src.startswith('//') and not src.startswith('data:'):
            clean_src = src.split('?')[0].split('#')[0]
            if not os.path.exists(clean_src):
                print(f'BROKEN SRC in {f}: {src}')
