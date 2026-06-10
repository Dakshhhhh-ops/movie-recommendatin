# 🎬 Movie Recommender System

A content-based Movie Recommender System built with Python and Streamlit that suggests similar movies based on user selection. The application uses a precomputed similarity matrix and fetches movie posters dynamically using the TMDB API.

## 🚀 Live Demo

🔗 https://movie-recommendatin-vc9scof9jl9ustsvxbafd4.streamlit.app/

## 📌 Features

- Search and select movies from a dropdown menu
- Get top 5 similar movie recommendations
- Fetch movie posters using TMDB API
- Fast recommendations using a precomputed similarity matrix
- Interactive web interface built with Streamlit
- Cloud deployed on Streamlit Community Cloud

## 🛠️ Tech Stack

- Python
- Streamlit
- Pandas
- Pickle
- Requests
- TMDB API

## 📂 Project Structure

```bash
movie-recommendation/
│
├── main.py
├── movie_dict.pkl
├── movies.pkl
├── requirements.txt
├── README.md
├── .streamlit/
│   └── secrets.toml
└── .gitignore
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Dakshhhhh-ops/movie-recommendatin.git
cd movie-recommendatin
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate:

**Windows**

```bash
venv\Scripts\activate
```

**Mac/Linux**

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure TMDB API Key

Create:

```bash
.streamlit/secrets.toml
```

Add:

```toml
TMDB_API_KEY = "YOUR_TMDB_API_KEY"
```

### 5. Run the Application

```bash
streamlit run main.py
```

## 🧠 How It Works

1. User selects a movie.
2. The system finds the movie index.
3. Similarity scores are retrieved from the similarity matrix.
4. Top 5 most similar movies are selected.
5. TMDB API fetches movie poster information.
6. Recommendations are displayed in the Streamlit interface.

## 📊 Dataset

The movie dataset contains metadata such as:

- Movie Title
- Movie ID
- Cast
- Crew
- Genres
- Keywords
- Overview

A content-based filtering approach is used to compute movie similarities.

## 🔑 API Used

### The Movie Database (TMDB)

https://www.themoviedb.org/

Used for:
- Movie details
- Movie posters
- Metadata retrieval

## 🌟 Future Improvements

- Improved recommendation accuracy
- Search by genre
- User authentication
- Movie ratings integration
- Hybrid recommendation system
- Better UI/UX
