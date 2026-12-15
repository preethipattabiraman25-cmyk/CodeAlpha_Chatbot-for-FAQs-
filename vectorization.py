
import json
from pathlib import Path

from sklearn.feature_extraction.text import TfidfVectorizer
from preprocessing import preprocess_text


# Find the FAQ dataset
BASE_DIR = Path(__file__).resolve().parent
FAQ_FILE = BASE_DIR / "data" / "faqs.json"


# Load FAQ questions
with open(FAQ_FILE, "r", encoding="utf-8") as file:
    faqs = json.load(file)


# Extract questions from the dataset
faq_questions = [faq["question"] for faq in faqs]


# Preprocess all FAQ questions
processed_questions = [
    preprocess_text(question)
    for question in faq_questions
]


# Create TF-IDF vectorizer
vectorizer = TfidfVectorizer()


# Convert questions into numerical vectors
faq_vectors = vectorizer.fit_transform(processed_questions)


if __name__ == "__main__":

    print("TF-IDF Vectorization Successful!")

    print("Total FAQs:", len(faq_questions))

    print("Vector Matrix Shape:", faq_vectors.shape)

    print("\nVocabulary:")

    print(vectorizer.get_feature_names_out())
