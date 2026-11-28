import pickle
import string

with open("data.pkl", "rb") as File:
    Data = pickle.load(File)

#print('First document id',Data[0][0])
#print('First document tokens',Data[0][1])
#print('Total number of documents',len(Data))

InvertedIndex = {}
Punctuations = string.punctuation
Digits = string.digits

for DocID, Tokens in Data:
    for Token in Tokens:
        
        #for Punc in Punctuations:
        #    Token = Token.replace(Punc,'')
        #for Digit in Digits:
        #    Token = Token.replace(Digit, '')
            
        if Token: 
            Token = Token.lower()
            if Token not in InvertedIndex:
                InvertedIndex[Token] = set()
            InvertedIndex[Token].add(DocID)

for Token in InvertedIndex:
    InvertedIndex[Token] = sorted(InvertedIndex[Token])

SortedInvertedIndex = {}
for Token in sorted(InvertedIndex.keys()):
    SortedInvertedIndex[Token] = InvertedIndex[Token]

del InvertedIndex

#count = 0
#for Token, DocID in SortedInvertedIndex.items():
#    if count < 2:
#        FirstFew = DocID[:5]
#        print(f"{Token}: {FirstFew}")
#        count += 1
#    else:
#        break

#DocCount = {}
#for Token, DocID in SortedInvertedIndex.items():
#    DocCount[Token] = len(DocID)
#
#Top30 = sorted(DocCount.items(), key = lambda x: x[1], reverse=True)[:30]
#print("Top 30 terms:")
#for token, count in Top30:
#    print(f"{token}: {count} documents")

def AND(Term1, Term2):
    print("Results for: " + Term1 +" AND "+ Term2)
    Term1 = Term1.lower()
    Term2 = Term2.lower()
    
    Doc1 = set(SortedInvertedIndex.get(Term1, []))
    Doc2 = set(SortedInvertedIndex.get(Term2, []))
    
    ANDresult = Doc1 & Doc2
    print("Number of documents: ", len(ANDresult))
    FirstFew = sorted(ANDresult)[:10]
    print("Documents: ", FirstFew)
    print("------------------------------------------------")

Queries = ["oil AND market",
"trade AND deficit",
"gold AND prices",
"economy AND growth",
"dollar AND interest",
"Iran AND Iraq"]

print("------------------------------------------------")
for query in Queries:
    if " AND " in query:
        term1, term2 = query.split(" AND ")
        AND(term1, term2)


