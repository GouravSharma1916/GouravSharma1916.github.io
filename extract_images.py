import re
import base64
from pathlib import Path

html_path = Path("index.html")
html = html_path.read_text(encoding="utf-8")

assets = Path("assets")
assets.mkdir(exist_ok=True)

count = 0

def extract_image(match):
    global count
    count += 1
    image_data = base64.b64decode(match.group(1))
    filename = f"wsai-workshop-{count}.jpg"
    (assets / filename).write_bytes(image_data)
    print(f"Extracted: assets/{filename}")
    return f'src="assets/{filename}"'

pattern = r'src="data:image/jpeg;base64,([^"]*)"'

updated_html, replacements = re.subn(pattern, extract_image, html)

if replacements:
    html_path.write_text(updated_html, encoding="utf-8")
    print(f"Successfully extracted {replacements} images.")
else:
    print("No matching embedded JPEG images found.")
