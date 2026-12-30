from pymongo import UpdateOne

from connect import abrir_bd
from inserts import id_libro


def mostrar(nombre, resultado):
    print(f"{nombre} | coincidencias: {resultado.matched_count}, cambios: {resultado.modified_count}")


def main():
    with abrir_bd() as db:
        libros = db.libros
        filtro = {"_id": id_libro(2)}
        quijote = libros.find_one(filtro)
        if quijote is None:
            raise RuntimeError("Ejecuta primero el punto 5.")

        cambio = libros.update_one(filtro, {"$inc": {"stock": 1}})
        mostrar("update_one", cambio)

        muestra = {"_id": {"$in": [id_libro(i) for i in range(1, 24)]}}
        mostrar("update_many", libros.update_many(muestra, {"$set": {"disponible": True}}))

        nuevo = libros.find_one(filtro)
        nuevo["titulo"] = "Don Quijote — edición nueva"
        mostrar("replace_one", libros.replace_one(filtro, nuevo))

        lote = [UpdateOne({"_id": id_libro(i)}, {"$set": {"stock": 5}}) for i in (1, 3)]
        mostrar("bulk_write", libros.bulk_write(lote))
        print("Stock de Don Quijote:", libros.find_one(filtro)["stock"])


if __name__ == "__main__":
    main()
