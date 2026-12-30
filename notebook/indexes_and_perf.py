from connect import abrir_bd


def etapas(plan):
    if isinstance(plan, dict):
        if "stage" in plan:
            yield plan["stage"]
        for valor in plan.values():
            yield from etapas(valor)
    elif isinstance(plan, list):
        for valor in plan:
            yield from etapas(valor)


def main():
    with abrir_bd() as db:
        libros = db.libros
        simple = libros.create_index("titulo", name="titulo_lab6")
        compuesto = libros.create_index([("autor", 1), ("anio", -1)], name="autor_anio_lab6")
        multikey = libros.create_index("categorias", name="categorias_lab6")
        unico = libros.create_index("isbn", unique=True, sparse=True, name="isbn_lab6")
        print("Índices creados:", simple, compuesto, multikey, unico)

        consulta = libros.find({"autor": "Cervantes"}, {"titulo": 1}).hint(compuesto)
        explicacion = consulta.explain()
        print("Plan ganador:", ", ".join(dict.fromkeys(etapas(explicacion["queryPlanner"]["winningPlan"]))))
        print("Claves examinadas:", explicacion["executionStats"]["totalKeysExamined"])

        libros.drop_index(simple)
        print("Índice eliminado:", simple)
        print("Índices vigentes:", ", ".join(libros.index_information()))


if __name__ == "__main__":
    main()
