"""Rebuild the public sitemap from Alpenglow's directory index pages."""
from pathlib import Path
from urllib.parse import quote
from xml.etree import ElementTree as ET

docs = Path(__file__).resolve().parent / "docs"
base = "https://christofmuc.github.io/alpenglow/"
root = ET.Element("urlset", xmlns="http://www.sitemaps.org/schemas/sitemap/0.9")
for page in sorted(docs.rglob("index.html")):
    if "noindex" in page.read_text(encoding="utf-8").lower():
        continue
    path = page.relative_to(docs).as_posix().removesuffix("index.html")
    ET.SubElement(ET.SubElement(root, "url"), "loc").text = base + quote(path)

ET.indent(root)
ET.ElementTree(root).write(docs / "sitemap.xml", encoding="utf-8", xml_declaration=True)
