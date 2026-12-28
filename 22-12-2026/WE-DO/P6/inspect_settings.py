from pathlib import Path

file_path = Path("data/settings.txt")
file_path.parent.mkdir(exist_ok=True)
file_path.write_text("theme=light\nlanguage=English", encoding="utf-8")

if file_path.exists():
    print(file_path.read_text(encoding="utf-8"))
else:
    print("Settings file not found")

file_path.unlink()

if file_path.exists():
    print("Settings file exists")
else:
    print("Settings file is absent")
