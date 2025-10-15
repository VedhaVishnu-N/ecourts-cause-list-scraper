from bs4 import BeautifulSoup

def extract_blocks(html):
    blocks = []
    soup = BeautifulSoup(html, "lxml")
    for tag in soup.find_all(['h1','h2','h3','h4','table']):
        if tag.name.startswith('h'):
            text = tag.get_text(" ", strip=True)
            if text:
                blocks.append({"type":"heading", "text":text})
        elif tag.name == 'table':
            rows = []
            for tr in tag.find_all("tr"):
                cols = [td.get_text(" ", strip=True) for td in tr.find_all(["td","th"])]
                if cols:
                    rows.append(cols)
            if rows:
                blocks.append({"type":"table", "rows":rows})
    return blocks
