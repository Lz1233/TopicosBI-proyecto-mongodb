# Laboratorio 6 · Caso MongoDB

Práctica de MongoDB y MongoDB Atlas con PyMongo para una biblioteca. La base de desarrollo se llama `biblioteca27` y los ejemplos usan datos bibliográficos de muestra.

## Preparar el entorno en Windows

```powershell
python -m venv myenv
.\myenv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Configura `MONGODB_URI`, `MONGODB_URI_ATLAS` y `MONGODB_NAME` en `.env`. La práctica usa MongoDB local. El archivo `.env` se conserva fuera del repositorio.

## Ejecutar la práctica

```powershell
python notebook/connect.py
python notebook/connect.py --destino atlas
python notebook/inserts.py
python notebook/ejecutar.py 6
```

Usa `python notebook/ejecutar.py <punto>` para ejecutar un punto de la guía. Ejecuta en orden del 3 al 13 para reproducir la práctica completa. `data/sample_data.json` contiene libros y editoriales de muestra. El tutorial interactivo está en `notebooks/tutorial_mongodb.ipynb`.

## Jenkins

El pipeline recibe `PUNTO` y `REVISION`. Cada build recupera el commit de ese punto, ejecuta su script y muestra el mensaje del commit. Usa MongoDB local con la base `biblioteca27_ci`. Ejecuta los builds en orden cuando la base de CI esté vacía.

## Evidencias

Cada punto tiene tres capturas de pantalla completa. La primera muestra el código y su ejecución en la terminal integrada de VS Code, la segunda muestra el commit en GitHub y la tercera el resultado en Jenkins. Los puntos 3, 4 y 5 incluyen una cuarta captura de MongoDB Compass.

| Punto | Commit | Build de Jenkins | Capturas |
| --- | --- | --- | --- |
| 3 | [Conecta con MongoDB](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/561c9b8a47b83947cda2e754febb1a2b4eb806d3) | [#2](http://localhost:8081/job/TopicosBI-proyecto-mongodb/2/) | [Cuatro capturas](evidence/punto-03/) |
| 4 | [Crea base y colecciones](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/d6541d9fdc7bbaa8f6ddf1d140495b5b6092c39e) | [#3](http://localhost:8081/job/TopicosBI-proyecto-mongodb/3/) | [Cuatro capturas](evidence/punto-04/) |
| 5 | [Inserta libros y editores](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/afd424baba5c001d53b22e7aff9b6e9e11ca65bb) | [#4](http://localhost:8081/job/TopicosBI-proyecto-mongodb/4/) | [Cuatro capturas](evidence/punto-05/) |
| 6 | [Consulta libros y filtros](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/67fbdd4407939ecd877cfd1908c1f2f2b8b769db) | [#5](http://localhost:8081/job/TopicosBI-proyecto-mongodb/5/) | [Tres capturas](evidence/punto-06/) |
| 7 | [Actualiza documentos](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/88ad9b7f383019f59da603fc67928db0d7e4dc37) | [#6](http://localhost:8081/job/TopicosBI-proyecto-mongodb/6/) | [Tres capturas](evidence/punto-07/) |
| 8 | [Demuestra eliminación segura](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/c1a378f915eb1d9fd6f210b98f10b3bac2653c6e) | [#7](http://localhost:8081/job/TopicosBI-proyecto-mongodb/7/) | [Tres capturas](evidence/punto-08/) |
| 9 | [Agrega operadores lógicos](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/9e7cc944ffebc11784356064e6404eda2a6d535f) | [#8](http://localhost:8081/job/TopicosBI-proyecto-mongodb/8/) | [Tres capturas](evidence/punto-09/) |
| 10 | [Consulta arrays y documentos](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/bf24a39b47ac722f1fd7d023fc0515e002d0df99) | [#9](http://localhost:8081/job/TopicosBI-proyecto-mongodb/9/) | [Tres capturas](evidence/punto-10/) |
| 11 | [Ordena y pagina consultas](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/cf274c2c2df38ed2bbd371de320b71e7beb0f1c4) | [#10](http://localhost:8081/job/TopicosBI-proyecto-mongodb/10/) | [Tres capturas](evidence/punto-11/) |
| 12 | [Crea índices y revisa planes](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/034742d35b7103117692a0dfafc659c96df2aa1a) | [#11](http://localhost:8081/job/TopicosBI-proyecto-mongodb/11/) | [Tres capturas](evidence/punto-12/) |
| 13 | [Agrega pipelines y tutorial](https://github.com/Lz1233/TopicosBI-proyecto-mongodb/commit/3622666c5898268c5b768ecd00dd530fdd960a67) | [#12](http://localhost:8081/job/TopicosBI-proyecto-mongodb/12/) | [Tres capturas](evidence/punto-13/) |
