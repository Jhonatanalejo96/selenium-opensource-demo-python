import random
import string


def random_text(prefix: str, length: int = 5) -> str:
    suffix = "".join(random.choices(string.ascii_lowercase + string.digits, k=length))
    return f"{prefix}{suffix}"


def random_code(length: int = 6) -> str:
    return "".join(random.choices(string.digits, k=length))
