from pathlib import Path

log_path = Path("data/auth.log")
print(f"Файл существует: {log_path.exists()}")
