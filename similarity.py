
import json
from pathlib import Path

from sklearn.metrics.pairwise import cosine_similarity

from preprocessing import preprocess_text
from vectorization import vectorizer, faq_vectors, faqs, faq_questions


def find_best_match(user_question):

    # Step 1: Preprocess user question
    processed_question = preprocess_text(user_question)

    # Step 2: Convert user question into TF-IDF vector
    user_vector = vectorizer.transform([processed_question])

    # Step 3: Calculate cosine similarity
    similarity_scores = cosine_similarity(
        user_vector,
        faq_vectors
    )

    # Step 4: Find the highest similarity score
    best_match_index = similarity_scores.argmax()

    # Step 5: Get similarity percentage
    best_score = similarity_scores[0][best_match_index]

    # Step 6: Set minimum matching threshold
    threshold = 0.20

    if best_score < threshold:
        return {
            "answer": "Sorry, I couldn't understand your question. Please try asking something related to college FAQs.",
            "matched_question": None,
            "similarity": round(float(best_score), 2)
        }

    # Step 7: Retrieve matching FAQ
    matched_faq = faqs[best_match_index]

    return {
        "answer": matched_faq["answer"],
        "matched_question": matched_faq["question"],
        "similarity": round(float(best_score), 2)
    }


if __name__ == "__main__":

    print("College FAQ Chatbot")
    print("-------------------")

    while True:

        user_question = input("\nYou: ")

        if user_question.lower() in ["exit", "quit", "bye"]:
            print("Chatbot: Goodbye!")
            break

        result = find_best_match(user_question)

        print("\nChatbot:", result["answer"])

        if result["matched_question"]:
            print("Matched FAQ:", result["matched_question"])
            print("Similarity Score:", result["similarity"])
