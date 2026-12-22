"""Build the recommender pickle files from the TMDB 5000 CSV dataset."""

import ast
import pickle
from pathlib import Path

import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"
MODEL = ROOT / "model"


def names(value):
    return [item["name"] for item in ast.literal_eval(value)]


def directors(value):
    return [item["name"] for item in ast.literal_eval(value) if item["job"] == "Director"]


def compact(values):
    return [value.replace(" ", "") for value in values]


def main():
    movies_path = DATA / "tmdb_5000_movies.csv"
    credits_path = DATA / "tmdb_5000_credits.csv"
    missing = [str(path) for path in (movies_path, credits_path) if not path.exists()]
    if missing:
        raise FileNotFoundError("Missing dataset file(s): " + ", ".join(missing))

    movies = pd.read_csv(movies_path).merge(pd.read_csv(credits_path), on="title")
    movies = movies[["movie_id", "title", "overview", "genres", "keywords", "cast", "crew"]]
    movies.dropna(inplace=True)
    movies["genres"] = movies["genres"].apply(names).apply(compact)
    movies["keywords"] = movies["keywords"].apply(names).apply(compact)
    movies["cast"] = movies["cast"].apply(names).apply(lambda cast: compact(cast[:3]))
    movies["crew"] = movies["crew"].apply(directors).apply(compact)
    movies["overview"] = movies["overview"].apply(lambda overview: overview.split())
    movies["tags"] = movies["overview"] + movies["genres"] + movies["keywords"] + movies["cast"] + movies["crew"]
    movie_list = movies.drop(columns=["overview", "genres", "keywords", "cast", "crew"])
    movie_list["tags"] = movie_list["tags"].apply(lambda tags: " ".join(tags))

    vector = CountVectorizer(max_features=5000, stop_words="english").fit_transform(movie_list["tags"]).toarray()
    similarity = cosine_similarity(vector)
    MODEL.mkdir(exist_ok=True)
    with (MODEL / "movie_list.pkl").open("wb") as output:
        pickle.dump(movie_list, output)
    with (MODEL / "similarity.pkl").open("wb") as output:
        pickle.dump(similarity, output)
    print(f"Built model for {len(movie_list)} movies in {MODEL}")


if __name__ == "__main__":
    main()
