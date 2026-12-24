from pathlib import Path

from typing import ClassVar


class Constants:

    BASE_DIR: ClassVar[str] = Path(__file__).resolve().parents[1]



def get_constants() -> Constants:
    return Constants()