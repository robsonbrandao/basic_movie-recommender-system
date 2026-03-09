import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

def load_data():
    movies = pd.read_csv("Data/movies.csv")
    ratings = pd.read_csv("Data/ratings.csv")
    return movies, ratings

def build_matrices(ratings):
    user_movie_matrix = ratings.pivot(
        index="userId",
        columns="movieId",
        values="rating"
    ).fillna(0)

    user_similarity = cosine_similarity(user_movie_matrix)

    df_user_similarity = pd.DataFrame(
        user_similarity,
        index=user_movie_matrix.index,
        columns=user_movie_matrix.index
    )

    return user_movie_matrix, df_user_similarity

def recommend_movies(user_id, movies, user_movie_matrix, df_user_similarity, top_n=5):
    if user_id not in user_movie_matrix.index:
        return pd.DataFrame(columns=["movieId", "title"]), "Usuário não encontrado."

    similar_users = df_user_similarity[user_id].sort_values(ascending=False).head(10)
    similar_users = similar_users[similar_users > 0]
    similar_users = similar_users.drop(user_id, errors="ignore")

    if similar_users.empty:
        return pd.DataFrame(columns=["movieId", "title"]), "Nenhum usuário similar encontrado."

    similar_users_ratings = user_movie_matrix.loc[similar_users.index]

    weighted_scores = similar_users_ratings.T.dot(similar_users) / similar_users.sum()

    unseen_movies = user_movie_matrix.loc[user_id] == 0
    recommended_movies = weighted_scores[unseen_movies].sort_values(ascending=False).head(top_n)

    recommended_movies_info = movies[movies["movieId"].isin(recommended_movies.index)].copy()
    recommended_movies_info["score"] = recommended_movies_info["movieId"].map(recommended_movies)

    return recommended_movies_info[["movieId", "title", "score"]].sort_values(
        by="score", ascending=False
    ), None