import json
import os
from pathlib import Path

CUSTOM_NODE_DIR = Path(__file__).resolve().parent

_CONFIG = None

with open(os.path.join(CUSTOM_NODE_DIR, "config.json"), "r", encoding="utf-8") as f:
    _config = json.loads(f.read())
