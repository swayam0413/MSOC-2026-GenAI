import urllib.request
import string
from collections import Counter

url = "https://raw.githubusercontent.com/spyguessgame-boop/own_dataset/refs/heads/main/data.txt"

# Read text from URL
with urllib.request.urlopen(url) as response:
    text_data = response.read().decode("utf-8")

text_data = text_data[:1000]

# Remove punctuation
text_data = text_data.translate(
    str.maketrans('', '', string.punctuation)
)

# Tokenize
tokens = text_data.lower().split()

print("Tokens:")
print(tokens)

print("\nTotal Tokens:", len(tokens))

token_counts = Counter(tokens)
most_frequent, count = token_counts.most_common(1)[0]

print("Most Frequent Token:", most_frequent)
print("Frequency:", count)