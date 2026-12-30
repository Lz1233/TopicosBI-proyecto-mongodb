from pymongo.errors import CollectionInvalid

from connect import abrir_bd


def main():
    with abrir_bd() as db:
        for nombre in ("libros", "editores"):
            try:
                db.create_collection(nombre)
                print(f"Colección creada: {nombre}")
            except CollectionInvalid:
                print(f"Colección disponible: {nombre}")

        colecciones = db.list_collection_names()
        if not {"libros", "editores"} <= set(colecciones):
            raise RuntimeError("Faltan las colecciones del laboratorio.")
        print(f"Base: {db.name}")
        print("Colecciones verificadas:", ", ".join(sorted(colecciones)))


if __name__ == "__main__":
    main()
