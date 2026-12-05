#!/usr/bin/env python3
"""Says which rundowns are due for a re-read, most urgent first.

No network. Reads pa-laws/rundowns.json (each entry's rating and the day it
was last checked) and pa-laws/flags.json (what the monthly job found new),
and writes pa-laws/upkeep.json. It changes no rundown.

An entry is due when its last check is older than its cycle:
  rating 4 or 5   every 3 months   (a bill, order or case is moving)
  rating 3        every 6 months
  rating 1 or 2   every 12 months
A flag from the monthly job (a new law on the country's list, or press about
the place) halves the wait. The order is by how far past due an entry is.

  python3 upkeep_queue.py PA_LAWS_DIR [N]      # N: how many to print, default 10
"""
import datetime, json, os, sys

CYCLE = {5: 91, 4: 91, 3: 182, 2: 365, 1: 365}     # days


def main(d, n=10):
    run = json.load(open(os.path.join(d, "rundowns.json"), encoding="utf-8"))
    fp = os.path.join(d, "flags.json")
    flags = json.load(open(fp, encoding="utf-8"))["entries"] if os.path.exists(fp) else {}
    today = datetime.date.today()
    rows = []
    for e in run["entries"]:
        f = flags.get(e["id"], {})
        flagged = bool(f.get("flag")) and (f.get("checked") is None or f["checked"] >= e["checked"])   # not yet looked at since the flag
        cycle = CYCLE[e["rating"]] // (2 if flagged else 1)
        age = (today - datetime.date.fromisoformat(e["checked"])).days
        rows.append({"id": e["id"], "jur": e["jur"], "law": e["law"], "rating": e["rating"], "checked": e["checked"],
                     "age_days": age, "cycle_days": cycle, "over_by": age - cycle, "due": age >= cycle,
                     "why_flagged": f.get("why", []) if flagged else []})
    rows.sort(key=lambda r: (-r["over_by"], -r["rating"], r["id"]))
    due = [r for r in rows if r["due"]]
    json.dump({"generated": today.isoformat(), "due": len(due), "entries": rows},
              open(os.path.join(d, "upkeep.json"), "w", encoding="utf-8"), ensure_ascii=False, separators=(",", ":"))
    print(len(due), "of", len(rows), "rundowns are due for a re-read.")
    for r in (due or rows)[:n]:
        print(("DUE  " if r["due"] else "next ") + r["id"].ljust(28), str(r["rating"]) + "/5", "checked", r["checked"],
              "| over by" if r["due"] else "| due in", abs(r["over_by"]), "days", "| " + "; ".join(r["why_flagged"]) if r["why_flagged"] else "")


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 10)
