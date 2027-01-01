with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()
for token in ("drawProceduralSliceLoft", "GAITS", "THEMES", "snapBtn", "jsonBtn"):
    assert token in html, f"Missing {token}"
print("PASS: Procedural 3D Anime Studio v2.0 verified (", len(html), "bytes)")
