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
