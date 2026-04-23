import os
from pathlib import Path
from sentence_transformers import SentenceTransformer, CrossEncoder

# 🔒 Forzar modo offline (no internet)
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HF_HUB_OFFLINE"] = "1"

# 📁 Obtener ruta base del proyecto (root/)
BASE_DIR = Path(__file__).resolve().parent.parent

# 📁 Rutas a los modelos locales
BI_ENCODER_PATH = BASE_DIR / "encoders" / "all-mpnet-base-v2"
CROSS_ENCODER_PATH = BASE_DIR / "encoders" / "ms-marco-MiniLM-L12-v2"

# ✅ Cargar modelos desde disco
bi_encoder = SentenceTransformer(str(BI_ENCODER_PATH))
cross_encoder = CrossEncoder(str(CROSS_ENCODER_PATH))

# -------------------------
# Ejemplo de uso
# -------------------------

query = "¿Qué es machine learning?"
docs = [
    "Machine learning es una rama de la inteligencia artificial.",
    "La capital de Francia es París.",
    "El aprendizaje automático permite a los sistemas aprender patrones."
]

# 1️⃣ Recuperación con bi-encoder
doc_embeddings = bi_encoder.encode(docs)
query_embedding = bi_encoder.encode(query)

# 2️⃣ Re-ranking con cross-encoder
pairs = [[query, doc] for doc in docs]
scores = cross_encoder.predict(pairs)

results = list(zip(docs, scores))
results.sort(key=lambda x: x[1], reverse=True)

print("\nResultados ordenados:\n")
for doc, score in results:
    print(f"{score:.4f} - {doc}")
