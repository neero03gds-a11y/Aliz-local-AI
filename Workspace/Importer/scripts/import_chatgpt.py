from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

INPUT_DIR = BASE_DIR / "input"
OUTPUT_DIR = BASE_DIR / "output"
LOG_DIR = BASE_DIR / "logs"
TEMP_DIR = BASE_DIR / "temp"

print("===================================")
print("      ALL-is Archive Importer")
print("===================================")
print()
print(f"Input mappa : {INPUT_DIR}")
print(f"Output mappa: {OUTPUT_DIR}")
print(f"Log mappa   : {LOG_DIR}")
print(f"Temp mappa  : {TEMP_DIR}")
print()

if not INPUT_DIR.exists():
    print("❌ Az input mappa nem található.")
else:
    print("✅ Az input mappa rendben.")