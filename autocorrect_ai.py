import re
from collections import Counter
from textblob import TextBlob
import re
# -------------------------------
# STEP 1: Prepare Text Corpus
# -------------------------------

def words(text):
    """Extract words from text and convert to lowercase"""
    return re.findall(r'\w+', text.lower())

# You can use any large English text file for better accuracy.
# Download a file like "big.txt" from:
# https://norvig.com/big.txt
with open('big.txt', 'r', encoding='utf8') as f:
    WORDS = Counter(words(f.read()))

# -------------------------------
# STEP 2: Probability Function
# -------------------------------

def P(word, N=sum(WORDS.values())):
    """Probability of `word` based on word frequency"""
    return WORDS[word] / N

# -------------------------------
# STEP 3: Candidate Generation
# -------------------------------

def correction(word):
    """Return the most probable spelling correction for a word"""
    return max(candidates(word), key=P)

def candidates(word):
    """Generate possible spelling corrections for word"""
    return (
        known([word]) or 
        known(edits1(word)) or 
        known(edits2(word)) or 
        [word]
    )

def known(words):
    """Filter the list to include only known words"""
    return set(w for w in words if w in WORDS)

# -------------------------------
# STEP 4: Edit Distance Functions
# -------------------------------

def edits1(word):
    """All edits that are one edit away from `word`"""
    letters = 'abcdefghijklmnopqrstuvwxyz'
    splits = [(word[:i], word[i:]) for i in range(len(word) + 1)]
    deletes = [L + R[1:] for L, R in splits if R]
    transposes = [L + R[1] + R[0] + R[2:] for L, R in splits if len(R) > 1]
    replaces = [L + c + R[1:] for L, R in splits if R for c in letters]
    inserts = [L + c + R for L, R in splits for c in letters]
    return set(deletes + transposes + replaces + inserts)

def edits2(word):
    """All edits that are two edits away from `word`"""
    return (e2 for e1 in edits1(word) for e2 in edits1(e1))

# -------------------------------
# STEP 5: Run AutoCorrect System
# -------------------------------

if __name__ == "__main__":
    print("🔤 AutoCorrect Tool (AI/ML Based)")
    print("---------------------------------")
    print("Type any incorrect English word to get suggestions.")
    print("Type 'exit' to quit.\n")

    while True:
        word = input("Enter a word: ").lower().strip()
        if word == 'exit':
            print("👋 Exiting AutoCorrect Tool.")
            break

        corrected = correction(word)
        blob = TextBlob(corrected)
        print(f"✅ Suggested Correction: {blob.correct()}")