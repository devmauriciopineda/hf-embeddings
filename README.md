# Hugging Face Embeddings

Este repositorio contiene una pequeña aplicación de ejemplo que carga modelos de embeddings locales de Hugging Face y expone dos formas de usar estos modelos:

1. A través de una API REST con FastAPI y Uvicorn.
2. Ejecutando un script de ejemplo directamente con Python.

## ¿Qué hace este proyecto?

- Carga dos modelos locales desde la carpeta `encoders/`:
  - `all-mpnet-base-v2` como bi-encoder para generar embeddings.
  - `ms-marco-MiniLM-L12-v2` como cross-encoder para re-ranking de textos.
- Ofrece endpoints para obtener embeddings y para reordenar una lista de textos según una consulta.
- Incluye un script de ejemplo que muestra cómo usar ambos modelos en memoria.
- Fuerza el modo offline con `TRANSFORMERS_OFFLINE=1` y `HF_HUB_OFFLINE=1` para no depender de internet.

## Estructura principal

- `app/main.py`: define la aplicación FastAPI, incluye el router de endpoints y ejecuta `load_models()` en el evento de arranque.
- `app/api/routers/embeddings.py`: expone los endpoints `/embeddings` y `/rerank`.
- `app/services/startup.py`: carga los modelos locales desde `encoders/` y devuelve los objetos `SentenceTransformer` y `CrossEncoder`.
- `app/services/embedding_service.py`: define la lógica para generar embeddings y re-rankear textos.
- `app/script.py`: ejemplo sencillo de uso de los dos modelos sin ejecutar la API.

## Uso como API

1. Activa tu entorno virtual:

   ```powershell
   .\env\Scripts\activate
   ```

2. Instala las dependencias si aún no lo has hecho:

   ```powershell
   pip install -r requirements.txt
   ```

3. Inicia el servidor Uvicorn:

   ```powershell
   uvicorn app.main:app --host 0.0.0.0 --port 85
   ```

4. Endpoints disponibles:

- `POST /embeddings`
  - Request body: `{ "texts": ["texto 1", "texto 2"] }`
  - Respuesta: vectores de embeddings para cada texto.

- `POST /rerank`
  - Request body: `{ "query": "mi consulta", "texts": ["texto 1", "texto 2"], "limit": 3 }`
  - Respuesta: textos reordenados por relevancia, con puntuaciones y ranking.

## Uso con `python app/script.py`

Alternativamente, puedes ejecutar el script de ejemplo:

```powershell
python app/script.py
```

Este script realiza lo siguiente:

- Define una consulta de ejemplo y una lista de documentos.
- Calcula embeddings de los documentos usando el bi-encoder.
- Reordena los documentos según la consulta usando el cross-encoder.
- Imprime los resultados ordenados con sus puntuaciones.

## Qué hace `app/services/startup.py`

El archivo `app/services/startup.py` se encarga de:

- Forzar el modo offline para Transformers y Hugging Face Hub.
- Resolver la ruta base del proyecto.
- Cargar los modelos locales `all-mpnet-base-v2` y `ms-marco-MiniLM-L12-v2` desde el directorio `encoders/`.
- Devolver los objetos `SentenceTransformer` y `CrossEncoder` listos para usar.

## Notas

- Asegúrate de tener los modelos descargados en `encoders/` antes de iniciar la aplicación.
- El proyecto está diseñado para funcionar sin conexión gracias a los modelos locales y las variables de entorno offline.
