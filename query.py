import nltk
import threading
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
from cache import Cache

seek_lock = threading.Lock()
query_lock = threading.Lock()
query_postings = []
query_cache = Cache(200)

def worker_thread_binary_search(token, seek_index, file_index, query_lock, seek_lock):
    data = query_cache.get(token)
    print("Checked Cache")
    if not data:
        print("Performing Binary Search")
        data = binary_search(token, seek_index, file_index, seek_lock)
    with query_lock:
        query_postings.append(data)

def convert_seek_into_dict():
    result = dict()
    # with open("/Users/egatchal/Desktop/Projects/index_data/index_seek.txt") as seek_file:
    with open("/Users/shika/Assignment3/index_seek.txt") as seek_file:
        line = seek_file.readline()
        while(line):
            value = line.split(":", 1)
            token = value[0]
            seek = int(value[1])
            result[token] = seek
            line = seek_file.readline()
    return result

def convert_index_list_into_dict():
    result = dict()
    # with open("/Users/egatchal/Desktop/Projects/index_data/index_list.txt") as index_list_file:
    with open("/Users/shika/Assignment3/index_list.txt") as index_list_file:
        line = index_list_file.readline()
        while(line):
            value = line.split(":", 1)
            token = int(value[0])
            url = value[1].strip()
            result[token] = url
            line = index_list_file.readline()
    return result

def convert_index_urls_into_dict():
    result = dict()
    # with open("/Users/egatchal/Desktop/Projects/index_data/index_urls.txt") as index_urls:
    with open("/Users/shika/Assignment3/index_urls.txt") as index_urls:
        line = index_urls.readline()
        while(line):
            value = line.split(":", 1)
            token = int(value[0])
            url = value[1].strip()
            result[token] = url
            line = index_urls.readline()
    return result

# data that is small enough to store in memory
index_index = list(convert_seek_into_dict().items())
index_list = convert_index_list_into_dict()
index_urls = convert_index_urls_into_dict()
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

def is_in_cache(token_list, query_cache) -> bool:
    for token in token_list:
        if token not in query_cache.cache:
            return False
    return True

def process_query(query) -> list:
    '''Trims and stems the query and returns a list of tokens in the query'''
    token_list = query.split()

    if is_in_cache(token_list, query_cache):
        return token_list

    if len(token_list) <= 3 or get_query_proportion(token_list) <= 0.35:
        stemming.porter2_stemming_tokens(token_list)
        return token_list

    trimmed_query = remove_stopwords(query)
    stemming.porter2_stemming_tokens(trimmed_query)
    return trimmed_query

def find_query(query, index_file):
    '''Gathers and returns the intersecting URLs from the query tokens.'''
    starttime = time.time()
    trimmed_query  = process_query(query)
    print(f"P1 Time: {time.time()-starttime}")
    
    threads = []
    for token in trimmed_query:
        thread = threading.Thread(target=worker_thread_binary_search, args=(token, index_index, index_file, query_lock, seek_lock))
        thread.start()
        threads.append(thread)
    
    for thread in threads:
        thread.join()
    print(f"P2 Time: {time.time()-starttime}")
    documents = intersect_query_terms(query_postings)

    # print(f"P333 Time: {time.time()-starttime}")
    # print(query_cache.cache)

    # print(query_order)
    page_rank_desc = get_query_score(trimmed_query, documents, dict(query_postings))
    # print(page_rank_desc)

    print(f"P4 Time: {time.time()-starttime}")
    # files = get_files(documents.keys(), index_list)
    print(f"P5 Time: {time.time()-starttime}")
    urls = get_urls(documents.keys(), index_urls)
    print(f"P6 Time: {time.time()-starttime}")
    urls = get_top5_urls(urls)
    return urls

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

# def query_occurrences_per_page(dictionary) -> dict:
#     '''Returns a dict of tokens and their list of page existences along with their token occurrence count. '''
#     pattern = r'\d+:\d+'
#     word_with_occurs = dict()

#     # NOTE: !!!
#     # if we are looking for all tokens that are similar too, use this
#     # for example, "Classes" gets trimmed to "Class", but when we find all occurrences we will
#     # get the list from BOTH "Classes" & "Class" even tho its been trimmed
#     # with open("index.txt", 'r') as file:
#     #     for line in file:
#     #         for word in dictionary:
#     #             if word in line:
#     #                 matches = re.findall(pattern, line)
#     #                 if word not in word_with_occurs:
#     #                     word_with_occurs[word] = list(matches)
#     #                 break


#     with open("index.txt", 'r') as file:
#         for line in file:
#             for word in dictionary:
#                 if word == line.split(':')[0]:
#                     matches = re.findall(pattern, line)
#                     if word not in word_with_occurs:
#                         word_with_occurs[word] = list(matches)
#                     break
#     return word_with_occurs

def binary_search(token, seek_index, index_file, lock):
    min_pos = 0
    max_pos = len(seek_index)-1

    while min_pos <= max_pos:
        mid_pos = min_pos + (max_pos-min_pos) // 2
        value = seek_index[mid_pos]
        mid_token = value[0]
        
        if token == mid_token:
            seek_pos = int(value[1])
            with lock:
                index_file.seek(seek_pos)
                line = index_file.readline()
            data = line.split(':', 1)
            return (data[0], decode_posting_list(data[1]))
        elif token < mid_token:
            max_pos = mid_pos-1
        else:
            min_pos = mid_pos+1

    return None

def get_query_proportion(token_list) -> float:
    count = sum(1 for token in token_list if token.lower() not in stop_words)
    return count / len(token_list)

def pos_to_weight(positions, threshold=50):
    """
    Calculate the positional weight based on the positions of the tokens.
    
    Parameters:
    - positions: List of positions where the token appears in the document.
    - threshold: Position threshold to determine importance.

    Returns:
    - A proportion representing the positional weight.
    """
    if not positions:
        return 0

    count = sum(1 for pos in positions if pos <= threshold)
    weight = count / len(positions)

    return weight


def get_query_score(query_list,docs,query_postings) -> list:
    '''Returns a total query score from the intersecting pages of the query tokens.\n
    (based on token occurrence and total size of the indexer)
    '''
    scores = dict()
    query_len = len(query_list)
    query_freq = to_dict(query_list)
    for term in query_list:
        list_list = query_postings[term].get()
        for elem in list_list:
            if elem not in scores:
                scores[elem.d_id] = 0 
            tf_idf = elem.tf_idf
            freq = query_freq[term]
            weight = tag_to_weight(elem.fields)
            pos_weight = pos_to_weight(elem.positions)
            scores[elem.d_id] += tf_idf * freq + weight + pos_weight
            
        
        # for pg, postings_list in docs.items():
        #     postings_list = postings_list.get()
        #     value = 0
        #     for post in postings_list:
        #         # cosine_score = cosine_sim_score(query_len, post, query_freq[term]) 
        #         weight = tag_to_weight(post.fields)
        #         # value = (post.tf_idf + weight + cosine_score) / 3
        #         value = post.tf_idf + weight
        #     if pg not in scores:
        #         scores[pg] = value / len(postings_list)
    for pg, postings_list in docs.items():
        postings_list = postings_list.get()
        scores[pg] /=len(postings_list)

    tuple_list = [(key, value) for key,value in scores.items()]
    tuple_list.sort(key=lambda x: x[1], reverse=True)
    return tuple_list

def to_dict(query_list) -> dict:
    query_freq = dict()
    for elem in query_list:
        if elem not in query_freq:            
            query_freq[elem] = 1
        else:
            query_freq[elem] += 1
    return query_freq

def tag_to_weight(tag_set) -> float:
    if not tag_set:
        return 0.0

    tag_weights = {
        'title': 1.0,
        'header': 0.9,
        'h1': 0.9,
        'h2': 0.8,
        'h3': 0.8,
        'h4': 0.5,
        'h5': 0.4,
        'h6': 0.3,
        'strong': 0.8,
        'b':0.8
    }
    
    value = 0
    for tag in tag_set:
        value += tag_weights.get(tag, 0.0)

    normalized_score = value / len(tag_set)
    return normalized_score

def cosine_sim_score(query_len, post, value) -> float:
    score = (post.frequency * value) / query_len
    return score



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
    # index1 = "/Users/egatchal/Desktop/Projects/index_data/index.txt"
    index1 = "/Users/shika/Assignment3/index.txt"
    with open(index1, "r+") as f1:
        query = input("Enter query (q to quit): ")
        while query.strip() != "q":  # Check if input is empty or only whitespace
            starttime = time.time()
            urls = find_query(query, f1)
            endtime = time.time()
            print(f"Time: {endtime-starttime}")
            print_top5_urls(urls)
            for query in query_postings:
                query_cache.put(query[0], query)
            query_postings.clear()

            query = input("Enter query: ")
    print("END")
    
    # test_list = get_documents(result)
    # print(test_list)

    #  =====================================================
    # Example Token List from the Stemming.py 
    # tokens = ["stresses", "gaps", "gas", "ties", "cries", "stress", "agreed", "feed", "fished", "pirating", "falling", "dripping", "hoping"]
    # test = st.porter2_stemming_tokens(tokens)
    # print(test)


