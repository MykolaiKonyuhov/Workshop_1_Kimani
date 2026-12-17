import requests
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

DATA = ROOT / "data" / "raw"
DATA.mkdir(parents=True, exist_ok=True)

url = (
    "https://ec.europa.eu/eurostat/api/dissemination/"
    "sdmx/3.0/data/dataflow/ESTAT/nama_10_gdp/1.0/*.*.*.*"
)

params = {
    "c[freq]": "A",
    "c[unit]": "CLV_PCH_PRE",
    "c[na_item]": "B1GQ",
    "c[geo]": "BE,BG,CZ,DK,DE,EE,IE,EL,ES,FR,HR,IT,CY,LV,LT,LU,HU,MT,NL,AT,PL,PT,RO,SI,SK,FI,SE",
    "c[TIME_PERIOD]": ",".join(str(year) for year in range(2000, 2026)),
    "compress": "false",
    "format": "csvdata",
    "formatVersion": "2.0",
    "lang": "en",
    "labels": "name"
}

response = requests.get(url, params=params, timeout=60)
response.raise_for_status()

output = DATA / "gdp_raw.csv"
output.write_bytes(response.content)

print("GDP data downloaded successfully!")
print("Saved to:", output)