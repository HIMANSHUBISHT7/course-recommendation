"""Builds docs/courses.json for the web demo, using the same data and ranking as main.py.

Run after the data or the ranking changes:  python build_demo.py
"""

import json
import re
from pathlib import Path

import pandas as pd

from main import COURSE_DATA_PATH, SIMILARITY_PATH, recommend_courses


def clean(value):
    """The source CSV lost punctuation to U+FFFD: restore apostrophes, blank the rest."""
    text = re.sub(r"(?<=\w)\ufffd(?=(?:s|t|d|m|ll|re|ve)\b)", "\u2019", str(value))
    return " ".join(text.replace("\ufffd", " ").split())


def build(course_data, similarity_matrix):
    """One entry per title, plus the positions of its most similar titles."""
    first = course_data.drop_duplicates(subset="Course Name")
    first = first[~first["Course Name"].str.lower().duplicated()]
    position = {name.lower(): i for i, name in enumerate(first["Course Name"])}
    courses, similar = [], []
    for _, row in first.iterrows():
        text = clean(row["Course Description"])
        if len(text) > 220:
            text = text[:220].rsplit(" ", 1)[0] + "…"
        courses.append([clean(row["Course Name"]), clean(row["University"]), row["Course URL"], text])
        found = recommend_courses(row["Course Name"].lower(), course_data, similarity_matrix)
        similar.append([position[r["course_name"].lower()] for r in found])
    return {"courses": courses, "similar": similar}


if __name__ == "__main__":
    data = build(pd.read_csv(COURSE_DATA_PATH), pd.read_pickle(SIMILARITY_PATH))
    out = Path("docs/courses.json")
    out.write_text(json.dumps(data, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    print(f"{len(data['courses'])} courses, {out.stat().st_size / 1e6:.1f} MB")
