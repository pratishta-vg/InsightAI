import os
from pinecone import Pinecone
from dotenv import load_dotenv

load_dotenv()

REQUIRED_VARS = [
    "OPENAI_API_KEY",
    "PINECONE_API_KEY",
    "PINECONE_TEXT_INDEX",
    "PINECONE_IMAGE_INDEX",
]


def _load_real(name: str) -> str:
    value = os.getenv(name)
    if not value or value.startswith("your_"):
        problems = []
        for var in REQUIRED_VARS:
            current = os.getenv(var)
            if not current or current.startswith("your_"):
                problems.append(f"    - {var} (still placeholder or empty)")
        raise SystemExit(
            "\n[config] backend/.env is not filled in yet.\n"
            "         Edit backend/.env and replace these placeholders with real values:\n"
            + "\n".join(problems)
            + "\n         File: backend/.env — then restart uvicorn.\n"
        )
    return value


pc = Pinecone(api_key=_load_real("PINECONE_API_KEY"))

text_index = pc.Index(_load_real("PINECONE_TEXT_INDEX"))
image_index = pc.Index(_load_real("PINECONE_IMAGE_INDEX"))
