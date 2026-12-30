from bson import ObjectId

from connect import abrir_bd


def main():
    with abrir_bd() as db:
        libros = db.libros
        campos = {"titulo": 1, "autor": 1, "anio": 1}
        catalogo = list(libros.find({}, campos))
        print(f"find() | {len(catalogo)} libros")
        for libro in catalogo[:5]:
            print(f"  {libro['titulo']} ({libro['anio']})")

        autor = {"autor": "Gabriel García Márquez"}
        coincidencias = list(libros.find(autor, campos))
        print("Por autor:", "; ".join(libro["titulo"] for libro in coincidencias))

        recientes = {"anio": {"$gte": 1950}}
        print("Año >= 1950:", libros.count_documents(recientes))

        ejemplo = libros.find_one({"_id": ObjectId("600000000000000000000001")}, campos)
        if ejemplo is None:
            raise RuntimeError("Ejecuta primero el punto 5.")
        print("find_one por ObjectId:", ejemplo["_id"], ejemplo["titulo"])


if __name__ == "__main__":
    main()
