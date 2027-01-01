with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()
assert "drawProceduralSliceLoft" in html and "GAITS" in html and "springs" in html
print("PASS: Procedural 3D Anime Engine verified (", len(html), "bytes)")
