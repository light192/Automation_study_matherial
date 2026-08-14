from __future__ import annotations

import shutil
import sys
from pathlib import Path

print(f"Python: {sys.version.split()[0]}")
print(f"Рабочая папка: {Path.cwd()}")
for command in ["git", "ssh", "ansible", "ansible-playbook"]:
    found = shutil.which(command)
    print(f"{command}: {found or 'не найден'}")

required = ["data", "reports", "src", "logs", "notes"]
missing = [name for name in required if not Path(name).exists()]
if missing:
    print("Не найдены папки проекта:", ", ".join(missing))
    raise SystemExit(1)
print("Базовая структура проекта найдена.")
