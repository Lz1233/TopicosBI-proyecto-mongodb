from uuid import uuid4

from connect import abrir_bd


def main():
    with abrir_bd() as db:
        coleccion = db.create_collection("libros_demo_borrado_" + uuid4().hex)
        try:
            coleccion.insert_many([
                {"titulo": "Borrador", "stock": 1},
                {"titulo": "Sin stock", "stock": 0},
                {"titulo": "Stock agotado", "stock": -1},
                {"titulo": "Ejemplar de prueba", "stock": 5},
            ])
            uno = coleccion.delete_one({"titulo": "Borrador"}).deleted_count
            varios = coleccion.delete_many({"stock": {"$lte": 0}}).deleted_count
            todos = coleccion.delete_many({}).deleted_count
            print(f"delete_one: {uno}")
            print(f"delete_many con filtro: {varios}")
            print(f"delete_many para vaciar la colección de prueba: {todos}")
            if (uno, varios, todos) != (1, 2, 1):
                raise RuntimeError("Los conteos de borrado no coinciden.")
            print("Libros del catálogo:", db.libros.count_documents({}))
        finally:
            coleccion.drop()


if __name__ == "__main__":
    main()
