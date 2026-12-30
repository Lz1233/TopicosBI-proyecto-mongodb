from connect import abrir_bd


def main():
    with abrir_bd() as db:
        libros = db.libros
        cursor = libros.find({}, {"titulo": 1, "anio": 1})
        pagina = list(cursor.sort([("anio", -1), ("_id", 1)]).skip(2).limit(5))
        print("Año descendente | saltar 2 | limitar 5")
        for libro in pagina:
            print(f"{libro['anio']} | {libro['titulo']}")
        print("Libros publicados desde 1900:", libros.count_documents({"anio": {"$gte": 1900}}))


if __name__ == "__main__":
    main()
