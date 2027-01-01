"""Calcula estadísticas básicas de una lista de números."""

import argparse
import statistics


def resumir(numeros):
    """Devuelve cantidad, media, mediana, mínimo y máximo."""
    if not numeros:
        raise ValueError("Se necesita al menos un número")
    return {
        "cantidad": len(numeros),
        "media": statistics.mean(numeros),
        "mediana": statistics.median(numeros),
        "minimo": min(numeros),
        "maximo": max(numeros),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("numeros", nargs="+", type=float)
    args = parser.parse_args()
    for nombre, valor in resumir(args.numeros).items():
        print(f"{nombre}: {valor:g}")


if __name__ == "__main__":
    main()
