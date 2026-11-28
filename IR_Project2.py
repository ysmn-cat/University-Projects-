import pickle
import string
import nltk
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from nltk.stem import WordNetLemmatizer

StopWords = set(list(stopwords.words('english'))[:50])
Stemmer = PorterStemmer()
Lemmatizer = WordNetLemmatizer()
with open("data.pkl", "rb") as File:
    Data = pickle.load(File)

InvertedIndex = {}
Punctuations = string.punctuation
Digits = string.digits

for DocID, Tokens in Data:
    for Token in Tokens:
        
        # Removing Punctuation and Digits
        for Punc in Punctuations:
            Token = Token.replace(Punc,'')
        for Digit in Digits:
            Token = Token.replace(Digit, '')
        
        # Lowercasing & Stopword Removal & Stemming & Lemmatization
        if Token: 
            Token = Token.lower()
            if Token not in StopWords:
                Token = Stemmer.stem(Token)
                Token = Lemmatizer.lemmatize(Token)
                
                if Token not in InvertedIndex:
                    InvertedIndex[Token] = set()
                InvertedIndex[Token].add(DocID)

# Lossy Pruning
PrunedIndex = {}
prune_threshold = 10
for Token in InvertedIndex:
    if len(InvertedIndex[Token]) >= prune_threshold:
        PrunedIndex[Token] = InvertedIndex[Token]
InvertedIndex = PrunedIndex

# Sorting Posting Lists and Inverted Index
for Token in InvertedIndex:
    InvertedIndex[Token] = sorted(InvertedIndex[Token])
InvertedIndex = dict(sorted(InvertedIndex.items()))

# Keeping Top 30 Terms
DocCount = {}
for Token, DocID in InvertedIndex.items():
    DocCount[Token] = len(DocID)
Top30 = sorted(DocCount.items(), key = lambda x: x[1], reverse=True)[:30]
#print("Top 30 terms:")
#for token, count in Top30:
#    print(f"{token}: {count} documents")
Top30Index = {}
for token, count in Top30:
    Top30Index[token] = InvertedIndex[token]
InvertedIndex = Top30Index

index_size = len(pickle.dumps(InvertedIndex))
vocab_size = len(InvertedIndex)
posting_bytes = 0
for token in InvertedIndex:
    posting_bytes = posting_bytes + len(InvertedIndex[token])
posting_bytes = posting_bytes * 4

print(f"Index size:     ", index_size)
print(f"Vocab size:     ", vocab_size)
print(f"Posting bytes:  ", posting_bytes)
print(f"Average Posting List Length: ", (posting_bytes/4)/vocab_size)

