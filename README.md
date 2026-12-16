# Course Recommendation

A Streamlit app that suggests Coursera courses similar to one you search for, using a
precomputed similarity matrix with fuzzy matching on the course name.

**[Try the live demo](https://himanshubisht7.github.io/course-recommendation/)**, no install needed.

**Tech:** Python, pandas, scikit-learn, Streamlit.

## Run
```bash
pip install -r requirements.txt
streamlit run main.py
```
Test with `pip install pytest && pytest`.

`main.py` is the app. It uses `Coursera.csv` and `similarity.pkl`.

The live demo in `docs/` is a static page. `python build_demo.py` regenerates its data with the
same ranking as the app (about 5 minutes). Unlike the app, it does not correct misspellings.

## Known limitations
- The code that built `similarity.pkl` (about 95 MB) is not in this repository.
- Search matches course titles only, not descriptions or skills.
