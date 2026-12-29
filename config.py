from dotenv import load_dotenv
from pathlib import Path

load_dotenv()

PROJECT_DIR = Path(__file__).resolve().parent
CHROMADB_PATH = str(PROJECT_DIR / "chroma_db")
DOCS_PATH = str(PROJECT_DIR / "docs")
EMBEDDINGS_MODEL = "text-embedding-3-large"