from connect import abrir_bd

POR_AUTOR = [
    {"$group": {"_id": "$autor", "libros": {"$sum": 1}}},
    {"$sort": {"libros": -1, "_id": 1}},
]
POR_CATEGORIA = [
    {"$unwind": "$categorias"},
    {"$group": {"_id": "$categorias", "libros": {"$sum": 1}}},
    {"$sort": {"libros": -1, "_id": 1}},
]
CON_EDITOR = [
    {"$lookup": {"from": "editores", "localField": "editor_id", "foreignField": "_id", "as": "editor"}},
    {"$unwind": {"path": "$editor", "preserveNullAndEmptyArrays": True}},
    {"$match": {"editor.nombre": {"$exists": True}}},
    {"$project": {"_id": 0, "titulo": 1, "editor": "$editor.nombre"}},
    {"$sort": {"titulo": 1}},
]


def main():
    with abrir_bd() as db:
        for nombre, pipeline in (("$group por autor", POR_AUTOR), ("$unwind por categoría", POR_CATEGORIA),
                                 ("$lookup con editores", CON_EDITOR)):
            resultado = list(db.libros.aggregate(pipeline))
            print(f"{nombre} | {len(resultado)} resultados")
            for fila in resultado[:3]:
                print(" ", fila)


if __name__ == "__main__":
    main()
