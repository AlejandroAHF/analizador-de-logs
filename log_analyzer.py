#!/usr/bin/env python3
"""
log_analyzer.py

Analiza un archivo de texto tipo log/eventos, identifica severidad (INFO/WARNING/ERROR)
y valida si cada línea contiene una marca de tiempo con formato correcto (YYYY-MM-DD).
Genera un resumen estadístico en consola.
"""

import re
import sys
import os
from dataclasses import dataclass
from collections import Counter
from datetime import datetime
from typing import Optional


# --- Patrones de reconocimiento ---
# Captura severidad entre corchetes: [INFO], [WARNING], [ERROR]
SEVERITY_PATTERN = re.compile(r"\[(INFO|WARNING|ERROR)\]", re.IGNORECASE)

# Busca una fecha en formato YYYY-MM-DD en cualquier parte de la línea
DATE_PATTERN = re.compile(r"\b(\d{4}-\d{2}-\d{2})\b")

VALID_SEVERITIES = {"INFO", "WARNING", "ERROR"}


@dataclass
class ParsedLine:
    raw: str
    severity: Optional[str]
    date_str: Optional[str]
    date_valid: bool
    message: str
    is_malformed: bool  # True si falta severidad válida o la fecha es inválida/ausente


def validate_date(date_str: Optional[str]) -> bool:
    """Verifica que la fecha exista y sea una fecha real (no solo que matchee el regex)."""
    if not date_str:
        return False
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


def parse_line(line: str) -> ParsedLine:
    """
    Parsea una línea de log extrayendo severidad, fecha y mensaje.
    No asume orden fijo de los campos: busca cada patrón de forma independiente
    y luego limpia el mensaje removiendo lo ya identificado.
    """
    raw = line.rstrip("\n")
    stripped = raw.strip()

    # Severidad
    sev_match = SEVERITY_PATTERN.search(stripped)
    severity = sev_match.group(1).upper() if sev_match else None
    severity_ok = severity in VALID_SEVERITIES

    # Fecha
    date_match = DATE_PATTERN.search(stripped)
    date_str = date_match.group(1) if date_match else None
    date_ok = validate_date(date_str)

    # Mensaje: lo que queda después de remover severidad y fecha
    message = stripped
    if sev_match:
        message = message.replace(sev_match.group(0), "")
    if date_match:
        message = message.replace(date_match.group(0), "")
    message = message.strip(" -:\t")

    is_malformed = (not severity_ok) or (not date_ok)

    return ParsedLine(
        raw=raw,
        severity=severity if severity_ok else None,
        date_str=date_str,
        date_valid=date_ok,
        message=message,
        is_malformed=is_malformed,
    )


def read_file(path: str) -> list[str]:
    """Lee el archivo línea por línea. Lanza excepción clara si no existe o no es legible."""
    if not os.path.isfile(path):
        raise FileNotFoundError(f"No se encontró el archivo: {path}")
    with open(path, "r", encoding="utf-8", errors="replace") as f:
        return [line for line in f if line.strip() != ""]


def analyze(lines: list[str]) -> tuple[list[ParsedLine], Counter]:
    """Procesa todas las líneas y devuelve la lista parseada + contador de severidades."""
    parsed = [parse_line(line) for line in lines]
    severity_counter = Counter(p.severity for p in parsed if p.severity is not None)
    return parsed, severity_counter


def print_report(parsed: list[ParsedLine], severity_counter: Counter, show_malformed_detail: bool = True) -> None:
    total = len(parsed)
    malformed = [p for p in parsed if p.is_malformed]

    print("\n" + "=" * 50)
    print(" RESUMEN DE ANÁLISIS DE LOG")
    print("=" * 50)
    print(f"Total de eventos procesados: {total}")
    print("\nEventos por severidad:")
    for level in ("INFO", "WARNING", "ERROR"):
        print(f"  - {level:<8}: {severity_counter.get(level, 0)}")

    unknown_severity = total - sum(severity_counter.values())
    if unknown_severity > 0:
        print(f"  - (sin severidad reconocida): {unknown_severity}")

    print(f"\nLíneas mal formateadas o incompletas: {len(malformed)} / {total}")

    if malformed and show_malformed_detail:
        print("\nDetalle de líneas problemáticas:")
        for p in malformed:
            motivo = []
            if p.severity is None:
                motivo.append("severidad inválida/ausente")
            if not p.date_valid:
                motivo.append("fecha inválida/ausente")
            print(f"  · [{', '.join(motivo)}] -> \"{p.raw}\"")

    print("=" * 50 + "\n")


def get_file_path_from_user() -> str:
    """
    Obtiene la ruta del archivo a analizar.
    Prioriza el argumento de línea de comandos; si no existe, lo pide por consola.
    """
    if len(sys.argv) > 1:
        return sys.argv[1]
    return input("Ingresa la ruta del archivo de log a analizar: ").strip()


def main() -> None:
    path = get_file_path_from_user()
    try:
        lines = read_file(path)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        sys.exit(1)
    except OSError as e:
        print(f"Error al leer el archivo: {e}")
        sys.exit(1)

    if not lines:
        print("El archivo está vacío o no contiene líneas válidas.")
        sys.exit(0)

    parsed, severity_counter = analyze(lines)
    print_report(parsed, severity_counter)


if __name__ == "__main__":
    main()
