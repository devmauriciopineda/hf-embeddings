import os
from pathlib import Path

from sentence_transformers import CrossEncoder, SentenceTransformer

# 🔒 Forzar modo offline (no internet)
os.environ["TRANSFORMERS_OFFLINE"] = "1"
os.environ["HF_HUB_OFFLINE"] = "1"


def load_models():
    BASE_DIR = Path(__file__).resolve().parents[2]

    BI_ENCODER_PATH = BASE_DIR / "encoders" / "all-mpnet-base-v2"
    CROSS_ENCODER_PATH = BASE_DIR / "encoders" / "ms-marco-MiniLM-L12-v2"

    bi_encoder = SentenceTransformer(str(BI_ENCODER_PATH))
    cross_encoder = CrossEncoder(str(CROSS_ENCODER_PATH))

    return bi_encoder, cross_encoder
