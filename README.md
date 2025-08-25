# 🎬 Movie Semantic Search Assignment

This repository contains my solution for the semantic search on movie plots assignment using **SentenceTransformers (all-MiniLM-L6-v2)**.

## 📌 Objective
Build a semantic search engine for movie plots where, given a query (e.g., *"spy thriller in Paris"*), the system finds the most relevant movies from the dataset.

## ⚙️ Setup Instructions
1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/movie-search-assignment.git
   cd movie-search-assignment
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate   # macOS/Linux
   venv\Scripts\activate    # Windows
   ```

3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

4. Run the notebook:
   ```bash
   jupyter notebook movie_search_solution.ipynb
   ```

## 🧪 Testing
Run unit tests with:
```bash
python -m unittest tests/test_movie_search.py -v
```

## 🚀 Usage Example
```python
from movie_search import search_movies

results = search_movies("spy thriller in Paris", top_n=3)
print(results)
```

## 📂 Expected Repository Structure
```
movie-search-assignment/
├── movies.csv                # Dataset
├── movie_search_solution.ipynb  # Jupyter notebook
├── movie_search.py           # Python module (for testing)
├── tests/
│   └── test_movie_search.py  # Unit tests
├── requirements.txt
└── README.md
```

## ✅ Notes
- Ensure `movies.csv` is in the same directory when running the notebook or tests.
- Modify the query inside the notebook to explore other searches.
