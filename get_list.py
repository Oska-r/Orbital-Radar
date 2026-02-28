import requests
import os

def get_list():
    local_file = f"satellite_data.txt"

    # Wenn die TLE-Daten bereits lokal gespeichert sind, lade sie
    if os.path.exists(local_file):
        with open(local_file, "r") as file:
            lines = file.readlines()
    else:
        url = "https://celestrak.org/NORAD/elements/gp.php?GROUP=active&FORMAT=tle"

        response = requests.get(url)

        # Überprüfen ob die Request erfolgreich war
        if response.status_code == 200:
            lines = response.text.splitlines()

    satellite_names = []

    # Durch die Zeilen loopen und die Satellitennamen extrahieren
    for i in range(0, len(lines), 3):
        satellite_name = lines[i].strip()
        satellite_names.append(satellite_name)

    satellite_names.sort()
    return satellite_names