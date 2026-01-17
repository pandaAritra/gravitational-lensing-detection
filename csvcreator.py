# from bs4 import BeautifulSoup
# import csv

# # Load your HTML content (from a file or string)
# with open('new.html', 'r', encoding='utf-8') as f:
#     html_content = f.read()

# soup = BeautifulSoup(html_content, 'html.parser')

# # Find all img tags and get their src attributes
# img_tags = soup.find_all('img')
# img_srcs = [img.get('src') for img in img_tags if img.get('src')]

# # Write to CSV
# with open('img_src_log.csv', 'w', newline='', encoding='utf-8') as csvfile:
#     writer = csv.writer(csvfile)
#     writer.writerow(['img_src'])  # Header
#     for src in img_srcs:
#         writer.writerow([src])

# print("CSV file 'img_src_log.csv' generated successfully.")


from bs4 import BeautifulSoup
import csv

with open('new.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f, 'html.parser')

rows = []
for tr in soup.find_all('tr'):
    img = tr.find('img')
    tds = tr.find_all('td')
    # Find category in td (case-insensitive, only 'A', 'B', 'C')
    category = None
    for td in tds:
        text = td.get_text(strip=True).upper()
        if text in ['A', 'B', 'C']:
            category = text
            break
    if img and category:
        rows.append([img['src'], category])

with open('images.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(['img_src', 'category'])
    writer.writerows(rows)
