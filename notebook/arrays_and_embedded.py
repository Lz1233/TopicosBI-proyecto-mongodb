from connect import abrir_bd

FILTROS = {
    "$all": {"categorias": {"$all": ["novela", "realismo mágico"]}},
    "$size": {"categorias": {"$size": 2}},
    "$elemMatch": {"reseñas": {"$elemMatch": {"usuario": "juan", "puntos": {"$gte": 4}}}},
    "Documento embebido": {"editorial.nombre": "Sudamericana"},
    "$regex": {"titulo": {"$regex": "^La", "$options": "i"}},
}


def main():
    with abrir_bd() as db:
        for nombre, filtro in FILTROS.items():
            print(f"{nombre} | {db.libros.count_documents(filtro)} coincidencias")
            encontrados = db.libros.find(filtro, {"_id": 0, "titulo": 1}).limit(3)
            for libro in encontrados:
                print(" ", libro["titulo"])


if __name__ == "__main__":
    main()
