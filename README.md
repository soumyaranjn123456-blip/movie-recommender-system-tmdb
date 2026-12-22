# Movie Recommender System

Content based movie recommendations using the TMDB 5000 movie dataset.

## Run locally

From this directory, install the dependencies and start Streamlit:

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

The model artifacts are in `model/`. If you need to rebuild them, put
`tmdb_5000_movies.csv` and `tmdb_5000_credits.csv` in `data/`, then run:

```powershell
python build_model.py
```

The build script applies the same preprocessing and cosine similarity steps as
the notebook. The app resolves model paths relative to `app.py`, so it can be
started from this directory or another working directory.

Poster images use the TMDb API when `TMDB_API_KEY` is set in the environment.
Without a key, recommendations still work and poster images are omitted. Set
the variable in your shell before starting Streamlit; do not commit API keys.
