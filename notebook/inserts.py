import json
from pathlib import Path

from bson import ObjectId

from connect import abrir_bd

MUESTRA = Path(__file__).resolve().parents[1] / "data" / "sample_data.json"


def id_libro(numero):
    return ObjectId(f"60000000000000000000{numero:04x}")


def main():
    muestra = json.loads(MUESTRA.read_text(encoding="utf-8"))
    documentos = [dict(libro, _id=id_libro(i)) for i, libro in enumerate(muestra["libros"], 1)]
    ids = [libro["_id"] for libro in documentos]
    with abrir_bd() as db:
        existentes = {doc["_id"] for doc in db.libros.find({"_id": {"$in": ids}}, {"_id": 1})}
        primero, *restantes = documentos
        if primero["_id"] not in existentes:
            resultado = db.libros.insert_one(primero)
            print("insert_one | id:", resultado.inserted_id)
        else:
            print("insert_one | libro ya cargado:", primero["_id"])

        pendientes = [libro for libro in restantes if libro["_id"] not in existentes]
        insertados = db.libros.insert_many(pendientes).inserted_ids if pendientes else []
        print(f"insert_many | {len(insertados)} libros nuevos")

        for editor in muestra["editores"]:
            db.editores.replace_one({"_id": editor["_id"]}, editor, upsert=True)
        total = db.libros.count_documents({"_id": {"$in": ids}})
        if total != len(documentos):
            raise RuntimeError("El catálogo de muestra está incompleto.")
        print(f"Libros verificados: {total} | Editores: {len(muestra['editores'])}")


if __name__ == "__main__":
    main()
