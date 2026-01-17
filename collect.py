import csv
import os
import requests

base_url = "https://www-utap.phys.s.u-tokyo.ac.jp/~oguri/sugohi/"
images_folder = "images"

os.makedirs(images_folder, exist_ok=True)

img_urls = []
with open("img_src_log.csv", "r", encoding="utf-8") as csvfile:
    reader = csv.reader(csvfile)
    next(reader)  # Skip header
    for row in reader:
        src = row[0]
        full_url = base_url + src if not src.startswith("http") else src
        img_urls.append((full_url, os.path.basename(src)))

for url, filename in img_urls:
    try:
        response = requests.get(url)
        response.raise_for_status()
        with open(os.path.join(images_folder, filename), "wb") as f:
            f.write(response.content)
        print(f"Downloaded: {filename}")
    except Exception as e:
        print(f"Failed to download {url}: {e}")