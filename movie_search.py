import pandas as pd
import numpy as np
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
movies = pd.read_csv('movies.csv')

# Load model and encode plots
model = SentenceTransformer('all-MiniLM-L6-v2')
plot_embeddings = model.encode(movies['plot'].tolist(), show_progress_bar=False)

def search_movies(query: str, top_n: int = 5) -> pd.DataFrame:
    """Search for the most relevant movies given a query."""
    query_embedding = model.encode([query])
    similarities = cosine_similarity(query_embedding, plot_embeddings)[0]
    top_indices = np.argsort(similarities)[::-1][:top_n]
    results = movies.iloc[top_indices].copy()
    results['similarity'] = similarities[top_indices]
    return results
