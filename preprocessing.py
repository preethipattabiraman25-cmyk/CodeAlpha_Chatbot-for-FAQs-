
import nltk
import re

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


# Load English stopwords
stop_words = set(stopwords.words("english"))

# Preserve important negative words
stop_words.discard("not")
stop_words.discard("no")
stop_words.discard("nor")

# Create lemmatizer
lemmatizer = WordNetLemmatizer()


def preprocess_text(text):

    # Step 1: Convert text into lowercase
    text = text.lower()

    # Step 2: Remove punctuation and special characters
    text = re.sub(r"[^a-z0-9\s]", " ", text)

    # Step 3: Tokenization
    words = word_tokenize(text)

    # Step 4: Remove stopwords
    filtered_words = []

    for word in words:
        if word not in stop_words:
            filtered_words.append(word)

    # Step 5: Lemmatization
    lemmatized_words = []

    for word in filtered_words:
        word = lemmatizer.lemmatize(word, pos="v")
        word = lemmatizer.lemmatize(word, pos="n")
        lemmatized_words.append(word)

    # Step 6: Join words into a sentence
    processed_text = " ".join(lemmatized_words)

    return processed_text
