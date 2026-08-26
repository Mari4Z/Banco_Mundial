"""
Módulo pequeño para consultar la API de AviationWeather (ADDs).
Usa el endpoint público: https://aviationweather.gov/adds/dataserver_current/httpparam

Funciones principales:
- fetch_metar(stations, ...)
- fetch_taf(stations, ...)

Devuelve JSON parseado cuando se solicita format='json'.
"""
from typing import Optional, Dict, Any
import requests

BASE_URL = "https://aviationweather.gov/adds/dataserver_current/httpparam"
DEFAULT_TIMEOUT = 15


class AviationWeatherError(RuntimeError):
    pass


def _request(data_source: str, params: Dict[str, Any], timeout: int = DEFAULT_TIMEOUT) -> Dict[str, Any]:
    params = params.copy()
    params.setdefault("requestType", "retrieve")
    params.setdefault("dataSource", data_source)
    params.setdefault("format", "json")

    try:
        resp = requests.get(BASE_URL, params=params, timeout=timeout)
        resp.raise_for_status()
    except requests.RequestException as e:
        raise AviationWeatherError(f"Error en la petición a AviationWeather: {e}")

    try:
        data = resp.json()
    except ValueError:
        raise AviationWeatherError("Respuesta no es JSON o no se pudo parsear")

    return data


def fetch_metar(stations: str, start_time: Optional[str] = None, end_time: Optional[str] = None,
                hours_before_now: Optional[int] = None, most_recent: Optional[bool] = None,
                timeout: int = DEFAULT_TIMEOUT) -> Dict[str, Any]:
    """
    Obtener METARs para una o varias estaciones.

    stations: cadena con códigos ICAO separados por comas, e.g. 'KSFO,KSJC' o 'KSFO'
    start_time / end_time: RFC3339-like (YYYY-MM-DDThh:mm:ssZ) o fecha/horas aceptadas por el API
    hours_before_now: alternativa para consultar las últimas N horas
    most_recent: si True, limita al último reporte por estación
    Devuelve el JSON retornado por el API (clave 'METAR' dentro de 'data').
    """
    params: Dict[str, Any] = {"stationString": stations}
    if start_time:
        params["startTime"] = start_time
    if end_time:
        params["endTime"] = end_time
    if hours_before_now is not None:
        params["hoursBeforeNow"] = str(hours_before_now)
    if most_recent:
        params["mostRecent"] = "true"

    return _request("metars", params, timeout=timeout)


def fetch_taf(stations: str, start_time: Optional[str] = None, end_time: Optional[str] = None,
              hours_before_now: Optional[int] = None, timeout: int = DEFAULT_TIMEOUT) -> Dict[str, Any]:
    """
    Obtener TAFs para una o varias estaciones.
    """
    params: Dict[str, Any] = {"stationString": stations}
    if start_time:
        params["startTime"] = start_time
    if end_time:
        params["endTime"] = end_time
    if hours_before_now is not None:
        params["hoursBeforeNow"] = str(hours_before_now)

    return _request("tafs", params, timeout=timeout)


if __name__ == "__main__":
    # Ejemplo rápido
    import argparse
    parser = argparse.ArgumentParser(description="Ejemplo: consultar METARs usando AviationWeather API")
    parser.add_argument("stations", help="Estaciones (ICAO) separadas por comas, e.g. KSFO,KSJC")
    parser.add_argument("-H", "--hours", type=int, default=1, help="Horas previas a consultar")
    args = parser.parse_args()

    res = fetch_metar(args.stations, hours_before_now=args.hours)
    from pprint import pprint
    pprint(res)
