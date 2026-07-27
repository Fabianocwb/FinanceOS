import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent


def carregar_configuracao():
    with open(BASE_DIR / "config.json", "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)