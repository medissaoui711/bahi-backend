import hashlib
import random

from app.config import settings


async def build_menu_embedding(name: str, description: str | None = None) -> list[float]:
    text = f"{name}\n{description or ''}"
    seed = int(hashlib.sha256(text.encode("utf-8")).hexdigest(), 16)
    rng = random.Random(seed)
    return [rng.uniform(-1, 1) for _ in range(settings.EMBEDDING_DIMENSION)]
