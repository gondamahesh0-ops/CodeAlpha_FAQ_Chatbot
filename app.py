import json
import re
from pathlib import Path

import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

DATA_FILE = Path(__file__).parent / "faqs.json"
SIMILARITY_THRESHOLD = 0.20

st.set_page_config(page_title="FAQ Chatbot", page_icon="💬", layout="centered")
st.title("💬 FAQ Chatbot")
st.caption("Ask a question and get the most relevant answer from the FAQ knowledge base.")

@st.cache_data
def load_faqs():
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)
    if not isinstance(data, list) or not data:
        raise ValueError("faqs.json must contain a non-empty list of FAQ objects.")
    return data

def clean_text(text):
    """Lowercase text and remove punctuation and extra whitespace."""
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    return re.sub(r"\s+", " ", text).strip()

def find_best_answer(question, faqs):
    questions = [clean_text(item["question"]) for item in faqs]
    cleaned_user_question = clean_text(question)

    if not cleaned_user_question:
        return None, 0.0

    # Fit TF-IDF on the FAQ questions plus the user's question.
    corpus = questions + [cleaned_user_question]
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), stop_words="english")
    matrix = vectorizer.fit_transform(corpus)

    scores = cosine_similarity(matrix[-1], matrix[:-1]).flatten()
    best_index = int(scores.argmax())
    best_score = float(scores[best_index])

    if best_score < SIMILARITY_THRESHOLD:
        return None, best_score

    return faqs[best_index], best_score

try:
    faqs = load_faqs()
except (OSError, json.JSONDecodeError, ValueError, KeyError) as error:
    st.error(f"Could not load the FAQ data: {error}")
    st.stop()

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant", "content": "Hello! Ask me anything about the sample FAQ topics."}
    ]

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

question = st.chat_input("Type your question here...")
if question:
    st.session_state.messages.append({"role": "user", "content": question})

    answer, score = find_best_answer(question, faqs)
    if answer:
        response = answer["answer"]
        response += f"\n\n*Match confidence (similarity): {score:.0%}*"
    else:
        response = (
            "Sorry, I couldn't find a close match in my FAQ knowledge base. "
            "Please try rephrasing your question or add this question to `faqs.json`."
        )

    st.session_state.messages.append({"role": "assistant", "content": response})
    st.rerun()

with st.sidebar:
    st.header("About this project")
    st.write("A simple FAQ chatbot using TF-IDF and cosine similarity.")
    st.write(f"**FAQs available:** {len(faqs)}")
    st.write("**Tools:** Python, Streamlit, scikit-learn")
    if st.button("Clear chat"):
        st.session_state.messages = []
        st.rerun()
