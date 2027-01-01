"""Regenerate the browser's exact fictional scenario fixtures without network."""
import json
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from src.research.simulator import simulation, SCENARIOS, MAX_DAYS
fixtures = {name: simulation(name, MAX_DAYS, "synthetic") for name in SCENARIOS}
(ROOT / "frontend/src/researchFixtures.json").write_text(
    json.dumps(fixtures, ensure_ascii=False, indent=2) + "\n", encoding="utf8")
