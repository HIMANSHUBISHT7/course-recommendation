import numpy as np
import pandas as pd

from main import get_closest_course_name, recommend_courses


def courses(*names):
    return pd.DataFrame({"Course Name": names, "Course URL": "u",
                         "Course Description": "d", "University": "x"})


def test_short_keyword_finds_a_course():
    df = courses("Introduction to Painting", "AI For Everyone")
    assert get_closest_course_name("ai", df) == "ai for everyone"
    assert get_closest_course_name("zzz", df) is None
    assert get_closest_course_name("   ", df) is None


def test_recommendations_skip_the_searched_course_and_repeated_titles():
    df = courses("A", "A", "B", "B", "C")
    similarity = np.array([[1, 1, 0.9, 0.9, 0.1]] * 5)
    assert [r["course_name"] for r in recommend_courses("a", df, similarity)] == ["B", "C"]
