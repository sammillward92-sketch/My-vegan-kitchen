import json, random
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
bank = json.loads((ROOT / "recipe-bank.json").read_text(encoding="utf-8"))["recipes"]
history_path = ROOT / "recipe-history.json"
try:
    history = json.loads(history_path.read_text(encoding="utf-8"))
except (FileNotFoundError, json.JSONDecodeError):
    history = {"used_titles": []}
used = set(history.get("used_titles", []))
available = [r for r in bank if r["title"] not in used]
rng = random.SystemRandom()
if len(available) >= 7:
    selected = rng.sample(available, 7)
    next_used = used | {r["title"] for r in selected}
else:
    # Use every remaining recipe, then top up from the previous cycle.
    previously_used = [r for r in bank if r["title"] in used]
    selected = list(available) + rng.sample(previously_used, 7 - len(available))
    next_used = {r["title"] for r in selected}
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
now = datetime.now(ZoneInfo("Europe/London"))
plan = {
    "weekId": now.strftime("%Y-%m-%d"),
    "generatedAt": now.isoformat(),
    "source": "My Vegan Kitchen free rotating recipe bank",
    "meals": [{"day": day, "recipe": recipe} for day, recipe in zip(days, selected)]
}
(ROOT / "weekly-plan.json").write_text(json.dumps(plan, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
history["used_titles"] = sorted(next_used)
(ROOT / "recipe-history.json").write_text(json.dumps(history, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print(f"Published {len(selected)} meals for week {plan['weekId']}")
