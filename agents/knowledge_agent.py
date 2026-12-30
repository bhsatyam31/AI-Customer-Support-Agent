
from pathlib import Path
import re

from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer, ENGLISH_STOP_WORDS
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

print("[FILE: agents/knowledge_agent.py] Loading policy search resources")

# Prepare the text-processing tools used by the policy search.
stemmer = PorterStemmer()
stop_words = ENGLISH_STOP_WORDS


def tokenize_and_stem(text):
    """Split text into useful words and reduce each word to its root form."""
    words = re.findall(r"\b[a-zA-Z]+\b", text.lower())
    return [stemmer.stem(word) for word in words if word not in stop_words]


policy_file = Path(__file__).parent.parent / "knowledge_base" / "returns_policy.txt"

with open(policy_file, "r", encoding="utf-8") as file:
    document = file.read()

# Split the policy into paragraphs so each paragraph can be searched separately.
chunks = [
    paragraph.strip()
    for paragraph in document.split("\n\n")
    if paragraph.strip()
]

# Build keyword-search vectors once when this module is loaded.
vectorizer = TfidfVectorizer(tokenizer=tokenize_and_stem, token_pattern=None)
chunk_vectors = vectorizer.fit_transform(chunks)

# Build semantic embeddings once and reuse them for each question.
embedding_model = SentenceTransformer("all-MiniLM-L6-v2")
chunk_embeddings = embedding_model.encode(chunks)


def search_policy(question, top_k=2):
    """Return up to ``top_k`` policy paragraphs relevant to a question."""
    print("[FILE: agents/knowledge_agent.py] search_policy() started")
    print("[KNOWLEDGE] Comparing question with policy paragraphs")

    question_vector = vectorizer.transform([question])

    # Keyword similarity compares the important words in the question.
    keyword_scores = cosine_similarity(question_vector, chunk_vectors)[0]

    # Semantic similarity compares the meaning of the question and paragraphs.
    question_embedding = embedding_model.encode([question])
    semantic_scores = cosine_similarity(question_embedding, chunk_embeddings)[0]

    # Give meaning a little more weight than exact keyword overlap.
    hybrid_scores = (0.4 * keyword_scores) + (0.6 * semantic_scores)

    top_indices = hybrid_scores.argsort()[::-1][:top_k]

    results = [
        chunks[i]
        for i in top_indices
        if keyword_scores[i] > 0 or semantic_scores[i] >= 0.30
    ]

    if not results:
        print("[KNOWLEDGE] No relevant policy paragraphs found")
        return "No relevant policy information found."

    print("[KNOWLEDGE] Policy retrieval completed")
    return "\n\n".join(results)
