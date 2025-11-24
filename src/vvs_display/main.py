"""
main.py
Fragt Abfahrten für eine Station (als String-ID) ab und gibt sie im Terminal aus.
"""

from datetime import datetime

from vvspy import get_departures

from vvs_display.config import get_station_from_env, get_limit_from_env


def fetch_departures(station_id: str, limit: int):
    """
    Hole Abfahrten für eine Station, die als String-ID angegeben ist.

    station_id: z.B. "de:08111:1234"
    limit: Anzahl der Abfahrten
    """
    return get_departures(station_id, limit=limit)


def format_departure(dep) -> str:
    """
    Formatiert eine Abfahrt im Format:
    [Linie] X Min (+Y Min) Ziel [AUSFALL]

    - countdown = effektive Minuten bis Abfahrt
    - delay wird NICHT addiert, nur informativ angezeigt
    """

    line_obj = dep.serving_line

    # Linienkennung (Busnummer)
    line_symbol = getattr(line_obj, "symbol", None)
    line_number = getattr(line_obj, "number", None)
    direction = getattr(line_obj, "direction", "")

    if line_symbol:
        line_label = line_symbol
    elif line_number:
        line_label = line_number
    else:
        line_label = "?"

    # Minuten bis Abfahrt (REAL, inkl. Verspätung)
    countdown = dep.countdown  # int

    # Verspätung
    delay = dep.delay  # int

    parts = []

    # Grundformat: [Linie] X Min
    parts.append(f"[{line_label}] {countdown} Min")

    # Zusatz: (+Y Min), aber NUR wenn delay > 0
    if delay and delay > 0:
        parts.append(f"(+{delay} Min)")

    # Ziel (Richtung)
    if direction:
        parts.append(direction)

    # Ausfall
    if getattr(dep, "cancelled", False):
        parts.append("[AUSFALL]")

    return " ".join(parts)

def print_departures(station_id: str, limit: int):
    """
    Hole Abfahrten für station_id und drucke sie.
    """
    #print(f"=== Abfahrten für Station-ID {station_id} ===")
    print(f"{datetime.now().strftime('%H:%M:%S | %d. %B %Y')}\n")


    departures = fetch_departures(station_id, limit)

    if not departures:
        print("Keine Abfahrten gefunden.")
        return

    for dep in departures:
        print(format_departure(dep))


if __name__ == "__main__":
    station_id = get_station_from_env()
    limit = get_limit_from_env()
    print_departures(station_id, limit)
