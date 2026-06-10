import pickle
import pandas as pd
import streamlit as st
import requests
import gdown
import os
# Put your NEW valid TMDB API key here

API_KEY = st.secrets["TMDB_API_KEY"]



def fetch_poster(movie_id):
    try:
        url = f"https://api.themoviedb.org/3/movie/{movie_id}?api_key={API_KEY}&language=en-US"

        response = requests.get(url, timeout=10)

        if response.status_code != 200:
            return None

        data = response.json()

        poster_path = data.get("poster_path")

        if poster_path:
            return f"https://image.tmdb.org/t/p/w500{poster_path}"

        return None

    except Exception:
        return None


def recommend(movie):
    index = movies[movies['title'] == movie].index[0]

    distances = sorted(
        list(enumerate(similarity[index])),
        reverse=True,
        key=lambda x: x[1]
    )

    recommended_movie_names = []
    recommended_movie_posters = []

    for i in distances[1:6]:
        movie_id = movies.iloc[i[0]].movie_id

        st.write(
            movies.iloc[i[0]].title,
            " | movie_id = ",
            movie_id
        )

        recommended_movie_names.append(
            movies.iloc[i[0]].title
        )

        recommended_movie_posters.append(
            fetch_poster(movie_id)
        )

    return recommended_movie_names, recommended_movie_posters


# ---------------- UI ----------------

st.title("🎬 Movie Recommender System")

# Load model files
movie_dict = pickle.load(open('movie_dict.pkl', 'rb'))
movies = pd.DataFrame(movie_dict)

if not os.path.exists("similarity.pkl"):
    file_id = "15pSGApQ7alrWzGPJ4wz8q4TXibahjlpF"
    gdown.download(
        f"https://drive.google.com/uc?id={file_id}",
        "similarity.pkl",
        quiet=False
    )

similarity = pickle.load(open("similarity.pkl", "rb"))

selected_movie = st.selectbox(
    "Type or select a movie from the dropdown",
    movies['title'].values
)

if st.button("Show Recommendation"):

    names, posters = recommend(selected_movie)

    cols = st.columns(5)

    for i in range(5):
        with cols[i]:
            st.write(names[i])

            if posters[i]:
                st.image(posters[i])
            else:
                st.write("Poster not available")