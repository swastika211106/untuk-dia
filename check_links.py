import os, re
files = ['index.html', 'model 2.html', 'Elegance portfolio.html']
for f in files:
    if not os.path.exists(f): continue
    with open(f, 'r', encoding='utf-8') as file:
        content = file.read()
    links = re.findall(r'href="([^"]+)"', content)
    print(f'--- {f} ---')
    for link in links:
        if not link.startswith('http') and not link.startswith('#') and not link.startswith('mailto') and not link.startswith('tel') and not link.startswith('//'):
            # Remove query params or hashes
            clean_link = link.split('?')[0].split('#')[0]
            if not os.path.exists(clean_link):
                print('BROKEN LINK:', link)
