from pathlib import Path


root = Path(__file__).parent
html = (root / "static/index.html").read_text()
js = (root / "static/app.js").read_text()

assert "<h2>LIVE ACTION</h2>" in html
assert "CURRENT FILE:" in js
assert "GYM MOVE:" in js
print("arena copy check OK")
