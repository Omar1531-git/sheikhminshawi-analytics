"""
Reproduces the key findings for the sheikhminshawi.com analytics project.

Expects the exported star-schema CSVs in a local data/ folder (not committed,
because the raw event data contains visitor-level information):
  data/fact_events.csv, data/dim_session.csv, data/dim_recitation.csv

Run:  python analysis/insights.py
"""
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parent.parent / "data"

events = pd.read_csv(DATA / "fact_events.csv", low_memory=False)
sessions = pd.read_csv(DATA / "dim_session.csv")
recitations = pd.read_csv(DATA / "dim_recitation.csv")

PLAY, DONE, FAIL, EARLY = (
    "recitation_play", "recitation_complete",
    "recitation_load_failed", "recitation_stopped_early",
)

# 1. Completion rate by platform (sessions with at least one play)
played = sessions[sessions["plays"] > 0]
by_platform = played.groupby("platform")[["plays", "completes"]].sum()
by_platform["completion_rate"] = by_platform["completes"] / by_platform["plays"]
print("\n1) Completion rate by platform")
print(by_platform.sort_values("completion_rate", ascending=False).round(3))

# 2. Load failures and early stops by platform
ev = events.merge(sessions[["session_key", "platform"]], on="session_key", how="left")
counts = (ev[ev["event_type"].isin([PLAY, FAIL, EARLY])]
          .groupby(["platform", "event_type"]).size().unstack(fill_value=0))
counts["load_fail_rate"] = counts.get(FAIL, 0) / counts[PLAY]
counts["stopped_early_rate"] = counts.get(EARLY, 0) / counts[PLAY]
print("\n2) Load failures and early stops per play, by platform")
print(counts[[PLAY, "load_fail_rate", "stopped_early_rate"]].round(3))

# 3. Completion rate by recording length
rec_events = events[events["event_type"].isin([PLAY, DONE])].merge(
    recitations[["recitation_id", "duration_min"]], on="recitation_id", how="left")
rec_events["length"] = pd.cut(rec_events["duration_min"], [0, 5, 15, 30, 60, 10_000],
                              labels=["<5 min", "5-15", "15-30", "30-60", "60+"])
by_length = rec_events.groupby(["length", "event_type"], observed=True).size().unstack(fill_value=0)
by_length["completion_rate"] = by_length[DONE] / by_length[PLAY]
print("\n3) Completion rate by recording length")
print(by_length.round(3))

# 4. Library coverage and concentration
plays = events[events["event_type"] == PLAY]
per_rec = plays.groupby("recitation_id").size().sort_values(ascending=False)
print("\n4) Library coverage")
print(f"Recordings played at least once: {per_rec.size} of {len(recitations)} "
      f"({per_rec.size / len(recitations):.0%})")
print(f"Top 10 recordings' share of all plays: {per_rec.head(10).sum() / len(plays):.0%}")

# 5. Sessions that start any playback
print("\n5) Engagement")
print(f"Sessions with at least one play: {(sessions['plays'] > 0).mean():.0%}")
