import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity

df = pd.read_csv("data.csv")

user_item_matrix = df.pivot_table(
    index='user_id',
    columns='product_id',
    values='rating'
).fillna(0)

similarity = cosine_similarity(user_item_matrix)

similarity_df = pd.DataFrame(
    similarity,
    index=user_item_matrix.index,
    columns=user_item_matrix.index
)

def recommend(user_id, top_n=2):
    similar_users = similarity_df[user_id].sort_values(ascending=False)[1:]

    recommended_items = set()

    for sim_user in similar_users.index:
        items = user_item_matrix.loc[sim_user]
        items = items[items > 3].index
        recommended_items.update(items)

        if len(recommended_items) >= top_n:
            break

    return list(recommended_items)[:top_n]