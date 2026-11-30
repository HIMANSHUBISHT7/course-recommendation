# Course Recommendation

A Streamlit app that suggests Coursera courses similar to one you search for, using a
precomputed similarity matrix with fuzzy matching on the course name.

**Tech:** Python, pandas, scikit-learn, Streamlit.

## Run
```bash
pip install -r requirements.txt
streamlit run main.py
```

## Files
- `main.py`: the app, using `Coursera.csv` and `similarity.pkl`.
- `app.py`: an earlier version. It expects columns that the CSV files here do not have, and
  contains a hard-coded local path, so it does not run as is.

## Known limitations
- The code that built `similarity.pkl` (about 95 MB) is not in this repository.
- No tests.
