"""
config.py
Konfigurationsmodul ohne Enum-Nutzung.
Verwendet einfache Strings für die Station, wie von vvspy empfohlen.
"""

import os
from typing import Optional
from dotenv import load_dotenv

load_dotenv()

# Default-Werte (du kannst sie später anpassen)
DEFAULT_STATION = "de:08111:2470"  # Beispiel, du trägst gleich deine ein
DEFAULT_LIMIT = 5


def get_station_from_env() -> str:
    """
    Lies die Station aus VVS_STATION.
    Erwartet einen einfachen String wie "de:08111:1234".
    """
    station = os.getenv("VVS_STATION")
    if not station:
        return DEFAULT_STATION
    return station


def get_limit_from_env() -> int:
    """
    Lies das Limit aus VVS_LIMIT (muss positive Ganzzahl sein).
    """
    raw = os.getenv("VVS_LIMIT")
    if not raw:
        return DEFAULT_LIMIT

    try:
        val = int(raw)
        if val <= 0:
            raise ValueError
        return val
    except ValueError:
        print(f"Warnung: Ungültiges Limit '{raw}', verwende Default.")
        return DEFAULT_LIMIT
