from pathlib import Path

LINE = 'Butter two thick sourdough slices, sandwich Gruyere and cheddar, then press in a skillet at 320F for 4 minutes per side until a crust forms and cheese melts.'

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
