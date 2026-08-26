"""Ejemplo de uso del módulo aviationweather.py
"""
from aviationweather import fetch_metar, fetch_taf


def main():
    # Ejemplo: obtener el METAR más reciente para KSFO en las últimas 2 horas
    try:
        metar = fetch_metar("KSFO", hours_before_now=2, most_recent=True)
        print("METAR result (KSFO):")
        print(metar.get('data', {}).get('METAR'))
    except Exception as e:
        print("Error obteniendo METAR:", e)

    # Ejemplo: obtener TAF para KSFO
    try:
        taf = fetch_taf("KSFO", hours_before_now=6)
        print("\nTAF result (KSFO):")
        print(taf.get('data', {}).get('TAF'))
    except Exception as e:
        print("Error obteniendo TAF:", e)


if __name__ == '__main__':
    main()
