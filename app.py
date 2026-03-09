import streamlit as st
from recommender import load_data, build_matrices, recommend_movies

st.set_page_config(page_title="Sistema de Recomendação de Filmes", layout="wide")

st.title("🎬 Sistema de Recomendação de Filmes")
st.write("Recomendador baseado em filtragem colaborativa usuário-usuário com similaridade do cosseno.")

@st.cache_data
def get_data():
    movies, ratings = load_data()
    return movies, ratings

@st.cache_resource
def get_model():
    movies, ratings = get_data()
    user_movie_matrix, df_user_similarity = build_matrices(ratings)
    return movies, ratings, user_movie_matrix, df_user_similarity

movies, ratings, user_movie_matrix, df_user_similarity = get_model()

st.sidebar.header("Parâmetros")
user_id = st.sidebar.number_input(
    "Escolha o ID do usuário",
    min_value=int(user_movie_matrix.index.min()),
    max_value=int(user_movie_matrix.index.max()),
    value=15,
    step=1
)

top_n = st.sidebar.slider("Quantidade de recomendações", 1, 20, 10)

if st.button("Gerar recomendações"):
    recommendations, error = recommend_movies(
        user_id=user_id,
        movies=movies,
        user_movie_matrix=user_movie_matrix,
        df_user_similarity=df_user_similarity,
        top_n=top_n
    )

    if error:
        st.warning(error)
    else:
        st.subheader(f"Recomendações para o usuário {user_id}")
        st.dataframe(recommendations, use_container_width=True)

        st.subheader("Filmes já avaliados pelo usuário")
        watched = ratings[ratings["userId"] == user_id].merge(movies, on="movieId")
        st.dataframe(
            watched[["movieId", "title", "rating"]].sort_values(by="rating", ascending=False),
            use_container_width=True
        )