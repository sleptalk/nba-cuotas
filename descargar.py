"""Descarga las cuotas NBA de The Odds API (Pinnacle y dos exchanges) y las guarda cifradas.

- La clave de la API llega como secreto ODDS_API_KEY y nunca se imprime.
- El archivo se cifra con clave_publica.asc: en este repo público solo queda el archivo cifrado.
  La llave para abrirlo está en el repo privado Modelo_nba.
- Costo: 3 créditos por corrida (3 mercados x 1 grupo de casas).
"""
import datetime
import json
import os
import subprocess
import sys
import tempfile
import urllib.error
import urllib.parse
import urllib.request

CASAS = "pinnacle,betfair_ex_eu,matchbook"
MERCADOS = "h2h,spreads,totals"

clave = os.environ.get("ODDS_API_KEY", "").strip()
if not clave:
    sys.exit("Falta el secreto ODDS_API_KEY en Settings > Secrets and variables > Actions.")

params = urllib.parse.urlencode({
    "apiKey": clave, "bookmakers": CASAS, "markets": MERCADOS,
    "oddsFormat": "decimal", "dateFormat": "iso",
})
url = "https://api.the-odds-api.com/v4/sports/basketball_nba/odds/?" + params

try:
    with urllib.request.urlopen(url, timeout=60) as r:
        eventos = json.load(r)
        cab = r.headers
except urllib.error.HTTPError as e:
    # No se imprime la URL porque lleva la clave.
    sys.exit(f"The Odds API respondió con error HTTP {e.code}.")
except Exception as e:
    sys.exit(f"No se pudo conectar con The Odds API ({type(e).__name__}).")

ahora = datetime.datetime.now(datetime.timezone.utc)
salida = {
    "descargado_utc": ahora.isoformat(timespec="seconds"),
    "casas": CASAS,
    "mercados": MERCADOS,
    "creditos_usados": cab.get("x-requests-used"),
    "creditos_restantes": cab.get("x-requests-remaining"),
    "costo_corrida": cab.get("x-requests-last"),
    "eventos": eventos,
}

os.makedirs("cuotas", exist_ok=True)
destino = f"cuotas/{ahora:%Y-%m-%d_%H%M}UTC.json.gpg"
with tempfile.TemporaryDirectory() as home:
    subprocess.run(
        ["gpg", "--homedir", home, "--batch", "--yes", "--quiet", "--trust-model", "always",
         "--recipient-file", "clave_publica.asc", "--output", destino, "--encrypt"],
        input=json.dumps(salida, ensure_ascii=False).encode(), check=True,
    )

print(f"{len(eventos)} partidos guardados (cifrados) en {destino}.")
print(f"Créditos restantes este mes: {cab.get('x-requests-remaining')}")
