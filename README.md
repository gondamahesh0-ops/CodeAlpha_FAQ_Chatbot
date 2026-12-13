# CodeAlpha FAQ Chatbot

A beginner-friendly FAQ chatbot built with Python, Streamlit, TF-IDF, and cosine similarity.

## Features
- Simple chat interface
- FAQ knowledge base stored in JSON
- Text cleaning and preprocessing
- TF-IDF text vectorization
- Cosine similarity to find the closest FAQ
- Fallback response when no suitable FAQ is found

## Project structure
```text
CodeAlpha_FAQ_Chatbot/
├── app.py
├── faqs.json
├── requirements.txt
└── README.md
```

## Requirements
- Python 3.9 or newer
- pip

## Run locally
1. Download or clone this repository.
2. Open a terminal in the project folder.
3. (Recommended) Create and activate a virtual environment.
4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Start the chatbot:

```bash
streamlit run app.py
```

Streamlit will display a local URL. Open it in your browser.

## How it works
1. The chatbot loads questions and answers from `faqs.json`.
2. It cleans the FAQ questions and the user's question.
3. TF-IDF converts the text into numerical vectors.
4. Cosine similarity compares the user's question with every FAQ question.
5. The chatbot returns the answer for the closest match if its similarity score passes the threshold.

## Customize the FAQ data
Edit `faqs.json`. Add FAQ entries using this format:

```json
{
  "question": "Your question here?",
  "answer": "Your answer here."
}
```

Keep all entries inside the JSON list and use valid JSON syntax.

## Example questions
- What is artificial intelligence?
- Explain machine learning.
- What is NLP?
- What is cosine similarity?
- How can I add more questions?

## Limitations
- This is a retrieval-based chatbot, not a generative AI chatbot.
- It can only answer questions covered by the FAQ knowledge base.
- Similarity scores are matching scores, not guaranteed probabilities of correctness.

## Future improvements
- Add more FAQ categories and larger datasets.
- Add multilingual support.
- Add admin functionality to update FAQs through the interface.
- Evaluate matching quality with a test-question dataset.

## Internship task
**CodeAlpha – Artificial Intelligence, Task 2: Chatbot for FAQs**

Use your own name and project details in your GitHub repository description. Test the project before submitting it.
