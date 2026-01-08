
import re
import nltk
from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer

nltk.download("stopwords")
nltk.download("wordnet")

STOP_WORDS = set(stopwords.words("english"))

# IMPORTANT: technical tokens we must NEVER remove
PROTECTED_TOKENS = {
    "sql", "ml", "ai", "nlp", "aws", "gcp", "ci", "cd", "ci/cd",
    "c++", "c#", "node.js"
}

lemmatizer = WordNetLemmatizer()

def clean_text(text: str) -> str:
    text = text.lower()

    # Normalize common skill patterns BEFORE tokenization
    text = re.sub(r"ci\s*/\s*cd", "ci/cd", text)
    text = re.sub(r"node\.js", "node.js", text)
    text = re.sub(r"c\+\+", "c++", text)
    text = re.sub(r"c#", "c#", text)

    # Keep letters, numbers, +, ., /
    text = re.sub(r"[^a-z0-9+./\s]", " ", text)

    tokens = text.split()
    cleaned_tokens = []

    for token in tokens:
        if token in PROTECTED_TOKENS:
            cleaned_tokens.append(token)
        elif token not in STOP_WORDS:
            cleaned_tokens.append(lemmatizer.lemmatize(token))

    return " ".join(cleaned_tokens)

if __name__ == "__main__":
    sample = "I have 2 years of experience in Python, Machine Learning and NLP!"
    print(clean_text(sample))
