import uuid


def generate_unique_email(domain: str = "example.com") -> str:
	"""Генерирует уникальный email для регистрации."""
	unique_part = uuid.uuid4().hex[:12]
	return f"autotest_{unique_part}@{domain}"
