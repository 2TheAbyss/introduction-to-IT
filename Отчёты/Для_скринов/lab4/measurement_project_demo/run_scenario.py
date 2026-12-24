"""Запуск main.py с указанным конфигом без ручного редактирования config.json.
Пример: python run_scenario.py config_bad.json
"""
import shutil
import sys
from pathlib import Path

import main

cfg_name = sys.argv[1] if len(sys.argv) > 1 else "config.json"
cfg_src = Path(cfg_name)
if not cfg_src.exists():
    raise SystemExit(f"Файл конфигурации не найден: {cfg_src}")

backup = Path("config.json").read_text(encoding="utf-8")
try:
    shutil.copyfile(cfg_src, "config.json")
    print(f"=== Сценарий: {cfg_name} ===")
    main.main()
finally:
    Path("config.json").write_text(backup, encoding="utf-8")
