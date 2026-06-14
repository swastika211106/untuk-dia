import re
import os

filepath = r"d:\PROJEK TIKTOK\FOR HER 1\index.html"
with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# Remove the placeholder divs completely
content = re.sub(r'<div class="ph-content">.*?</div>', '', content, flags=re.DOTALL)
content = re.sub(r'<div class="letter-right-ph">.*?</div>', '', content, flags=re.DOTALL)
content = re.sub(r'<div class="ms-ph">.*?</div>', '', content, flags=re.DOTALL)
content = re.sub(r'<div class="mq-ph">.*?</div>', '', content, flags=re.DOTALL)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(content)

print("Done!")
