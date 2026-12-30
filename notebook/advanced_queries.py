from connect import abrir_bd

FILTROS = {
    "$and explícito": {"$and": [{"autor": "Cervantes"}, {"anio": {"$lte": 1615}}]},
    "$and implícito": {"autor": "Cervantes", "anio": {"$lte": 1615}},
    "$or": {"$or": [{"autor": "Cervantes"}, {"anio": {"$gte": 1900}}]},
    "$not": {"anio": {"$not": {"$gte": 2000}}},
    "$nor": {"$nor": [{"anio": {"$lt": 1500}}, {"stock": 0}]},
}


def main():
    with abrir_bd() as db:
        for operador, filtro in FILTROS.items():
            muestra = db.libros.find(filtro, {"titulo": 1}).sort("anio", 1).limit(2)
            titulos = " / ".join(libro["titulo"] for libro in muestra)
            print(f"{operador} | {db.libros.count_documents(filtro)} coincidencias")
            print("  Ejemplos:", titulos)


if __name__ == "__main__":
    main()
