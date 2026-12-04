"""Set how many GB of experts Strata keeps in memory for the 125B (Qwen3.8-Flash-Next Q2_0).
  python3 arena-toggle.py 6         # 6 GB arena
  python3 arena-toggle.py default   # Strata's own pick (about 0.8 GB on a 16 GB Mac)
Restart the model afterwards. Tested on Strata 0.2.23."""
import json, sys
from pathlib import Path

CONFIG = Path.home() / ".local/share/strata/install/strata-q2_0.json"  # the 125B's run config

if len(sys.argv) != 2:
    sys.exit(__doc__)
if not CONFIG.exists():
    sys.exit(f"Not found: {CONFIG}\nRun the 125B once with `strata launch` (step 3) first. Newer Strata versions may keep it elsewhere.")
CONFIG.with_suffix(".json.bak").write_text(CONFIG.read_text())  # backup of Strata's own file
c = json.loads(CONFIG.read_text())
env = c.setdefault("env", {})
if sys.argv[1] == "default":
    env.pop("STRATA_METAL_ARENA_GB", None)
else:
    float(sys.argv[1])  # must be a number
    env["STRATA_METAL_ARENA_GB"] = sys.argv[1]
CONFIG.write_text(json.dumps(c, indent=2))
print("125B experts in memory:", env.get("STRATA_METAL_ARENA_GB", "default (Strata picks)"), "GB. Restart the model to apply.")
