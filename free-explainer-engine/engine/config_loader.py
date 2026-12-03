from pathlib import Path
import json
import shutil
from typing import Any


ROOT_DIR = Path(__file__).resolve().parent.parent


def load_config(config_path: Path | None = None) -> dict[str, Any]:
    path = config_path or (ROOT_DIR / "config.json")
    if not path.exists():
        raise FileNotFoundError(f"Config file not found: {path}")
    with path.open("r", encoding="utf-8") as f:
        cfg = json.load(f)
    for key in ("video", "hardware", "voice", "music", "subtitles", "paths"):
        if key not in cfg:
            raise ValueError(f"Missing required config section: '{key}'")
    return cfg


def get_free_disk_gb(path: Path | None = None) -> float:
    target = path or ROOT_DIR
    usage = shutil.disk_usage(str(target))
    return round(usage.free / (1024 ** 3), 2)
