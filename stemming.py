import re
from nltk.stem import WordNetLemmatizer, SnowballStemmer, LancasterStemmer
from porter2stemmer import Porter2Stemmer
stemmer1 = SnowballStemmer('english')
stemmer2 = LancasterStemmer()
stemmer3 = Porter2Stemmer()
# stemmer3 = WordNetLemmatizer()

def hybrid_stemming(token, length_threshold = 10):
    word = token[0]
    tag = token[1]
    # if re.search(r"[\-\.]", word):
    #     return (stemmer3.lemmatize(word), tag)
    if len(word) <= length_threshold:
        return (stemmer1.stem(word), tag)
    else:
        return (stemmer2.stem(word), tag)
        
        
def porter2_stemming_tokens(tokens):
    return [stemmer3.stem(token) for token in tokens]

def porter2_stem_word(word):
    return stemmer3.stem(word)


def hybrid_stemming_tokens(tokens):
    return [hybrid_stemming(token) for token in tokens]


if __name__ ==  "__main__":
    tokens = ["stresses", "gaps", "gas", "ties", "cries", "stress", "agreed", "feed", "fished", "pirating", "falling", "dripping", "hoping"]
    