import argparse
import runpy
from pathlib import Path

SCRIPTS = {
    3: "connect.py",
    4: "crear_colecciones.py",
    5: "inserts.py",
    6: "reads.py",
    7: "updates.py",
    8: "deletes.py",
    9: "advanced_queries.py",
    10: "arrays_and_embedded.py",
    11: "ordering.py",
    12: "indexes_and_perf.py",
    13: "aggregation_examples.py",
}


def main():
    parser = argparse.ArgumentParser(description="Ejecuta un punto del laboratorio.")
    parser.add_argument("punto", type=int, choices=SCRIPTS)
    args = parser.parse_args()
    script = Path(__file__).with_name(SCRIPTS[args.punto])
    print(f"Punto {args.punto} | {script.name}", flush=True)
    module = runpy.run_path(str(script))
    module["main"]()


if __name__ == "__main__":
    main()
