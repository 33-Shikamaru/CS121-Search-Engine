import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
# from stemming import porter2_stemming_tokens as st
import stemming
import os
from index_data import get_query_postings, query_postings_to_id, get_files, get_urls
from intersect import intersect_query_terms
import json
import time
# stopwords_list = set([
#     "a", "about", "above", "after", "again", "against", "all", "am", "an", "and", 
#     "any", "are", "aren't", "as", "at", "be", "because", "been", "before", "being", 
#     "below", "between", "both", "but", "by", "can't", "cannot", "could", "couldn't", 
#     "did", "didn't", "do", "does", "doesn't", "doing", "don't", "down", "during", 
#     "each", "few", "for", "from", "further", "had", "hadn't", "has", "hasn't", 
#     "have", "haven't", "having", "he", "he'd", "he'll", "he's", "her", "here", 
#     "here's", "hers", "herself", "him", "himself", "his", "how", "how's", "i", 
#     "i'd", "i'll", "i'm", "i've", "if", "in", "into", "is", "isn't", "it", "it's", 
#     "its", "itself", "let's", "me", "more", "most", "mustn't", "my", "myself", 
#     "no", "nor", "not", "of", "off", "on", "once", "only", "or", "other", "ought", 
#     "our", "ours", "ourselves", "out", "over", "own", "same", "shan't", "she", 
#     "she'd", "she'll", "she's", "should", "shouldn't", "so", "some", "such", "than", 
#     "that", "that's", "the", "their", "theirs", "them", "themselves", "then", "there", 
#     "there's", "these", "they", "they'd", "they'll", "they're", "they've", "this", 
#     "those", "through", "to", "too", "under", "until", "up", "very", "was", "wasn't", 
#     "we", "we'd", "we'll", "we're", "we've", "were", "weren't", "what", "what's", 
#     "when", "when's", "where", "where's", "which", "while", "who", "who's", "whom", 
#     "why", "why's", "with", "won't", "would", "wouldn't", "you", "you'd", "you'll", 
#     "you're", "you've", "your", "yours", "yourself", "yourselves", "b", "c", "d", "e", 
#     "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", 
#     "w", "x", "y", "z", "0", "1", "2", "3", "4", "5", "6", "7", "8", "9"
# ])

# Used the stop word set from nltk
stop_words = set(stopwords.words("english"))

'''
    query = "the quick brown fox jumps over the lazy dog"
    result = remove_stopwords(query)
    print(result) --> ['quick', 'brown', 'fox', 'jumps', 'lazy', 'dog']
'''
def remove_stopwords(query) -> list:
    trimmed_query = []
    if query:
        for word in query.split():
            if word.lower() not in stop_words:
                trimmed_query.append(word)
    return trimmed_query

''' Stem the tokens in the token list.
    Open the index file and read it line by line.
    For each line, split it into the word and the set of document IDs where the word is found.
    Check if the stemmed version of the word is in the list of stemmed tokens.
    Collect the document IDs for matching words.
    Return a dictionary mapping words to the sets of document IDs where they are found.
'''
# def find_using_index_file(token_list, filename="index.txt") -> list:
#     stemmed_list = stemming.porter2_stemming_tokens(token_list)
#     list_where_found = dict()
#     with open(filename, 'r') as file:
#         for line in file:
#             word, found_set = line.split(":")
#             stemmed_word = stemming.porter2_stem_word(word)
#             found_set = set(x for x in found_set if x.isdigit())
#             if stemmed_word in stemmed_list:
#                 # print("Original: {} | Stemmed: {} | Found in: {}".format(word, stemmed_word, found_set)) # was just for checking 
#                 list_where_found[word] = found_set
#     return list_where_found

def print_top5_urls(urls):
    for i, url in enumerate(urls, 1):
        if i > 5:
            break
        print(f"{i}: {url}")

def get_top5_urls(urls):
    result = []
    for i, url in enumerate(urls, 1):
        if i > 5:
            break
        result.append(url)
    return result

def score_query_postings():
    pass

def process_query(query):
    trimmed_query = remove_stopwords(query)
    stemming.porter2_stemming_tokens(trimmed_query)
    return trimmed_query

def find_query(query, filepath_index, filepath_index_list):
    trimmed_query  = process_query(query.lower())
    query_postings = get_query_postings(filepath_index, set(trimmed_query))
    query_postings_id = query_postings_to_id(query_postings)
    documents = intersect_query_terms(list(query_postings_id.values()))
    files = get_files(documents, filepath_index_list)
    urls = get_urls(files)
    urls = get_top5_urls(urls)
    return urls

if __name__ == "__main__": 
    # tokens = ["stresses", "gaps", "gas", "ties", "cries", "stress", "agreed", "feed", "fished", "pirating", "falling", "dripping", "hoping"]
    # sol = find_using_index_file(tokens)
    # print(sol)

    # f = open("index.txt")
    # f.seek(0)
    # f.readline()
    # print(len(f.readline()))
    # print(f.readline())


    # At least the following queries should be used to test your retrieval:
    index1 = "/Users/egatchal/Desktop/Projects/ReactFlaskBasic/flask-server/Assignment3/index.txt"
    index2 = "/Users/egatchal/Desktop/Projects/ReactFlaskBasic/flask-server/Assignment3/index_list.txt"
    
    query = input("Enter query (q to quit): ")
    while query.strip() != "q":  # Check if input is empty or only whitespace
        starttime = time.time()
        urls = find_query(query, index1, index2)
        print_top5_urls(urls)
        endtime = time.time()
        # print(f"Time: {endtime-starttime}")
        query = input("Enter query: ")
    print("END")
    
    # test_list = get_documents(result)
    # print(test_list)

    #  =====================================================
    # Example Token List from the Stemming.py 
    # tokens = ["stresses", "gaps", "gas", "ties", "cries", "stress", "agreed", "feed", "fished", "pirating", "falling", "dripping", "hoping"]
    # test = st.porter2_stemming_tokens(tokens)
    # print(test)


