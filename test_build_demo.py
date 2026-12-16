import numpy as np
import pandas as pd

from build_demo import build, clean


def test_one_entry_per_title_with_positions_of_similar_ones():
    df = pd.DataFrame({"Course Name": ["A", "A", "B", "C"], "University": "x", "Course URL": "u",
                       "Course Description": ["word " * 100, "d", "d", "d"]})
    similarity = np.array([[1, 1, 0.9, 0.2]] * 4)
    data = build(df, similarity)
    assert [c[0] for c in data["courses"]] == ["A", "B", "C"]
    assert data["similar"][0] == [1, 2]  # B then C, never A itself
    assert len(data["courses"][0][3]) <= 221


def test_broken_characters_in_the_dataset_are_cleaned_for_display():
    assert clean("You\ufffdll learn \ufffd it\ufffds  fun\ufffd") == "You\u2019ll learn it\u2019s fun"
