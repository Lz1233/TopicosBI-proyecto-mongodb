import argparse
import os
from contextlib import contextmanager
from pathlib import Path

from dotenv import load_dotenv
from pymongo import MongoClient

RAIZ = Path(__file__).resolve().parents[1]


@contextmanager
def abrir_bd(destino="local"):
    load_dotenv(RAIZ / ".env")
    uri = (
        os.getenv("MONGODB_URI_ATLAS")
        if destino == "atlas"
        else os.getenv("MONGODB_URI", "mongodb://localhost:27017/")
    )
    if not uri or "<" in uri or ">" in uri:
        raise ValueError("Configura MONGODB_URI_ATLAS en el archivo .env.")
    nombre = os.getenv("MONGODB_NAME", "biblioteca27")
    with MongoClient(uri, serverSelectionTimeoutMS=8000) as cliente:
        cliente.admin.command("ping")
        yield cliente[nombre]


def main(destino="local"):
    with abrir_bd(destino) as db:
        servidor = "localhost" if destino == "local" else "Atlas"
        print(f"Conexión verificada con MongoDB {servidor}.")
        print(f"Base: {db.name}")
        print("Colecciones:", db.list_collection_names())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--destino", choices=("local", "atlas"), default="local")
    main(parser.parse_args().destino)
