from pathlib import Path


class Cache:

    CACHE_DIR = Path("cache")

    @classmethod
    def get_cache_path(cls, pdf_path):

        cls.CACHE_DIR.mkdir(exist_ok=True)

        name = Path(pdf_path).stem

        return cls.CACHE_DIR / f"{name}.txt"