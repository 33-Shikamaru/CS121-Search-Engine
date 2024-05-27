import nltk
nltk.download('stopwords')
from nltk.corpus import stopwords
# from stemming import porter2_stemming_tokens as st
import stemming
import os
from index_data import get_query_postings, query_postings_to_id, get_files, get_urls
from intersect import intersect_query_terms
import json
from math import log
from posting import decode_posting_list
import re
import time

def convert_seek_into_dict():
    result = dict()
    with open("index_seek.txt") as seek_file:
        line = seek_file.readline()
        while(line):
            value = line.split(":")
            token = value[0]
            seek = int(value[1])
            result[token] = seek
            line = seek_file.readline()
    return result

index_list = list(convert_seek_into_dict.items())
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
# size_of_index = 0

'''
    query = "the quick brown fox jumps over the lazy dog"
    result = remove_stopwords(query)
    print(result) --> ['quick', 'brown', 'fox', 'jumps', 'lazy', 'dog']
'''
def remove_stopwords(query) -> list:
    '''Removes all stopwords from the query and returns a list of query words.'''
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
    '''Prints top 5 occurring URLs gathered from a user's query.'''
    for i, url in enumerate(urls, 1):
        if i > 5:
            break
        print(f"{i}: {url}")

def get_top5_urls(urls):
    '''Returns a list of the top 5 URLs gathered from user's query.'''
    result = []
    for i, url in enumerate(urls, 1):
        if i > 5:
            break
        result.append(url)
    return result


def process_query(query) -> list:
    '''Trims and stems the query and returns a list of tokens in the query'''
    token_list = query.split()
    if len(token_list) <= 3 or get_query_proportion(token_list) <= 0.35:
        stemming.porter2_stemming_tokens(token_list)
        return token_list

    trimmed_query = remove_stopwords(query)
    stemming.porter2_stemming_tokens(trimmed_query)
    return trimmed_query

def find_query(query, filepath_index, filepath_index_list):
    index_list = list(convert_seek_into_dict().items())
    with open(filepath_index, "r+") as index_file:
        '''Gathers and returns the intersecting URLs from the query tokens.'''
        trimmed_query  = process_query(query)
        query_postings = dict([binary_search(token, index_list, index_file) for token in trimmed_query]) # modified intersect_query terms to accept a list and output a list
            # documents = intersect_query_terms(list(query_postings_id.values()))
        documents = intersect_query_terms(query_postings)
            # look at code to map doc id to postings
        files = get_files(documents, filepath_index_list)
        urls = get_urls(files)
        urls = get_top5_urls(urls)
    # return urls

    # code to map doc id to postings
    # docID_posting_dict = {}
    # for docId in documents:
    #     postings_for_docID = posting_list.get_by_doc_id(docID) # new function in posting.py
    #     docId_posting_dict[doc_id] = postings_for_docID
    # return docID_posting_dict
    

# def get_query_score(query_list) -> list:
#     '''Returns a total query score from the intersecting pages of the query tokens.\n
#     (based on token occurrence and total size of the indexer)
#     '''
#     scores_per_page = dict()
#     trimmed_query = process_query(query)
#     query_postings = get_query_postings("index.txt", trimmed_query)
#     query_postings_id = query_postings_to_id(query_postings) # used only for the tf_idf

#     reduced = reduce_query_pages(query_postings_id)
#     occurrences_per_page = query_occurrences_per_page(query_postings)

#     for word in trimmed_query:
#         if word in reduced:
#             scores_per_page[word] = {}
#             df = len(query_postings_id[word])
#             idf = log(get_size_of_index()/ df)
#             count = 0
#             for page_id in occurrences_per_page[word]:
#                 # print(page_id)
#                 tf = page_id.split(':')[1]
#                 # print("Occurs:",tf)
#                 tf_idf = (1 + log(int(tf))) * idf
#                 occurrences_per_page[word][count] = tf_idf
#                 count += 1

#     return occurrences_per_page


# def get_page_exist_count(query_dict):
#     '''
#     Gets the size of a query's token set of pages (where it exists), and returns the counts as a list.\n
#     (Returned list maintains order of the query tokens)
#     '''
#     list_of_occurs = []
#     for key in query_dict:
#         list_of_occurs.append(len(query_dict[key]))
#     return list_of_occurs


def convert_seek_into_dict():
    result = dict()
    with open("index_seek.txt") as seek_file:
        line = seek_file.readline()
        while(line):
            value = line.split(":")
            token = value[0]
            seek = int(value[1])
            result[token] = seek
            line = seek_file.readline()
    return result

def query_occurrences_per_page(dictionary) -> dict:
    '''Returns a dict of tokens and their list of page existences along with their token occurrence count. '''
    pattern = r'\d+:\d+'
    word_with_occurs = dict()

    # NOTE: !!!
    # if we are looking for all tokens that are similar too, use this
    # for example, "Classes" gets trimmed to "Class", but when we find all occurrences we will
    # get the list from BOTH "Classes" & "Class" even tho its been trimmed
    # with open("index.txt", 'r') as file:
    #     for line in file:
    #         for word in dictionary:
    #             if word in line:
    #                 matches = re.findall(pattern, line)
    #                 if word not in word_with_occurs:
    #                     word_with_occurs[word] = list(matches)
    #                 break


    with open("index.txt", 'r') as file:
        for line in file:
            for word in dictionary:
                if word == line.split(':')[0]:
                    matches = re.findall(pattern, line)
                    if word not in word_with_occurs:
                        word_with_occurs[word] = list(matches)
                    break
    return word_with_occurs

def binary_search(token, seek_index, index_file):
    min_pos = 0
    max_pos = len(seek_index)-1

    while min_pos <= max_pos:
        mid_pos = min_pos + (max_pos-min_pos) // 2
        value = seek_index[mid_pos]
        mid_token = value[0]
        
        if token == mid_token:
            seek_pos = int(value[1])
            index_file.seek(seek_pos)
            line = index_file.readline()
            data = line.split(':', 1)
            return (data[0], decode_posting_list(data[1]))
        elif token < mid_token:
            max_pos = mid_pos-1
        else:
            min_pos = mid_pos+1

    return None
# def reduce_query_pages(postings_id):
#     ''''''
#     intersections = intersect_query_terms(list(postings_id.values()))
#     for key, page_set in postings_id.items():
#         for page in page_set:
#             if page in intersections:
#                 postings_id[key] = intersections
#                 break
#     return postings_id

def get_query_proportion(token_list) -> float:
    count = sum(1 for token in token_list if token.lower() not in stop_words)
    return count / len(token_list)

def get_query_score(query_list) -> float:
    '''Returns a total query score from the intersecting pages of the query tokens.\n
    (based on token occurrence and total size of the indexer)
    '''
    scores = []
    postings = get_query_postings("index.txt", query_list)
    for token, postings_list in postings.items():
        for post in postings_list.get():
            scores.append(post.tf_idf)
    return sum(scores)
        


if __name__ == "__main__": 
    # tokens = ["stresses", "gaps", "gas", "ties", "cries", "stress", "agreed", "feed", "fished", "pirating", "falling", "dripping", "hoping"]
    # sol = find_using_index_file(tokens)
    # print(sol)

    # query = "Classes The Transformative Irvine 2020ICS"
    # query = "to be or not to be"
    # trimmed = process_query(query)
    # print("List of query:", query)
    # print("List of trimmed query:", trimmed)

    # # print(get_query_proportion(query.split()))

    # total_query_score = get_query_score(trimmed)
    # print(total_query_score)


    # At least the following queries should be used to test your retrieval:
    index1 = "/Users/egatchal/Desktop/Assignments/CS121/Assignment3/index_seek.txt"
    index2 = "/Users/egatchal/Desktop/Assignments/CS121/Assignment3/index.txt"
    
    query = input("Enter query (q to quit): ")
    while query.strip() != "q":  # Check if input is empty or only whitespace
        starttime = time.time()
        urls = find_query(query, index2, index1)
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


