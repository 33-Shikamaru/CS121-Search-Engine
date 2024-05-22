import os
from parse import parse_document, compute_token_frequencies, compute_token_frequencies2
import stemming
from important_text import get_tokens_with_tags, get_text_from_json, get_tokens_without_tags
import pickle_storing
import query
from posting import Posting, PostingList, encode_posting, decode_posting, decode_posting_list
from math import log
id_to_document = dict()
len_of_docs = len(id_to_document)


def build_index(documents):
    '''Builds an inverted index from list of documents and returns a dict of updated information.'''
    index = dict()
    for n, d in enumerate(documents, 1):
        id_to_document[n] = d 
        text = get_text_from_json(d)
        stemmed_tokens = get_tokens_with_tags(text)
        stemming.porter2_stemming_tokens_with_tags(stemmed_tokens)
        stemmed_tokens = compute_token_frequencies(stemmed_tokens)
        for k, v in stemmed_tokens.items():
            if k not in index:
                index[k] = PostingList()
            index[k].add(Posting(n, v[0], v[1], v[2]))
        print(f"Document #: {n}, Document: {d}, Tokens: {len(index)}")
    index = dict(sorted(index.items()))

    for token, postings_list in index.items():
        postings = postings_list.get()
        for posting in postings_list.get():
            len_of_postings =len(postings)
            tf = 1 + log(posting.frequency)
            idf = log(len_of_docs/len_of_postings)
            tf_idf = tf * idf
            posting.tf_idf = tf_idf 

    return index


def build_index2(documents):
    '''Builds an inverted index from list of documents and returns a dict of updated information.'''
    index = dict()
    for n, d in enumerate(documents, 1):
        id_to_document[n] = d 
        text = get_text_from_json(d)
        tokens = get_tokens_without_tags(text)
        stemmed_tokens = stemming.porter2_stemming_tokens(tokens)
        token_frequencies = compute_token_frequencies2(stemmed_tokens)
        for k, v in token_frequencies.items():
            if k not in index:
                index[k] = PostingList
            index[k].append(Posting(n, v))
        print(f"Document #: {n}, Document: {d}, Tokens: {len(index)}")
    return index

def get_documents(folder_path, flag = True, file_count = 10):
    '''Gathers and returns a list of filepaths from a folder passed in.'''
    documents = []
    for root, _, files in os.walk(folder_path):
        if flag and len(documents) > file_count:
            break
        for filename in files:
            if flag and len(documents) > file_count:
                break
            documents.append(os.path.join(root, filename))
    return documents
    
def get_stats():
    '''Loads and prints statistical data from the .txt files using our Pickle storing system.'''
    p1 = pickle_storing.load_pickled_data("index_data.pickle")
    p2 = pickle_storing.load_pickled_data("id_doc_data.pickle")

    print("Number of Indexed Documents:", len(p2))
    print("Number of Unique Words:", len(p1))
    print("Size of Index (in Kilobytes):", pickle_storing.get_pickle_file_size("index_data.pickle"))

def save_index(index:dict[str, PostingList]):
    '''
    Saves a string containing page location and token count to to the index.txt file.\n
    Example: {token_exists_in_page} : {token_occurrence_count}
    '''
    with open("index.txt", "a+") as f:
        f.seek(0)
        f.truncate()
        
        for token, posting_list in index.items():
            entry = f"{token}: "
            
            for post in posting_list.get():
                entry += encode_posting(post)

            entry += "\n"
            f.write(entry)
    
    with open("index_list.txt", "a+") as f:
        f.seek(0)
        f.truncate()
        for k, v in id_to_document.items():
            entry = f"{k}: {v}\n"
            f.write(entry)

def get_size_of_index(index_dict) -> int:
    '''Gets the size of the index file.'''
    return len(index_dict)

def index_chunker(index) -> int:
    '''Split the index file into three separate chunks for efficiency.'''
    chunk_size = int(get_size_of_index(index)/3) + 1
    return chunk_size

def merge_indexes(batches) -> None:

    list_of_files = []
    for i in range(batches):
        list_of_files.append(open(f"index{i+1}.txt"))
    
    list_of_tokens = []    
    for index in list_of_files:
        try:
            index.readline()
            line = index.split(":",1)
            token = line[0]
            posting_list = line[1]
            list_of_tokens.append(tuple(token,posting_list))
        except:
            continue
    count = batches
    with open('large_index.txt', 'a+') as file_out:
        file_out.seek(0)
        file_out.truncate()
        while(count > 0):
            min_token, min_index = list_of_tokens[0], 0
            length = len(list_of_tokens)
            for i, token_i in enumerate(range(1, length), 1):
                value = list_of_tokens[token_i]
                if value[0] < min_token:
                    min_token, min_index = value, i  

            check = file_out.readlines()[-1]
            value = check.split(":",1)
            if check and value[0] == min_token[0]:
                # value.append(decode_posting(min_token))
                # find the last "\n" char and go one back and append to the posting
                # make sure to use .strip() ^
            else:
                entry = f"{min_token[0]}: {encode_posting(min_token[1])}\n"
                file_out.write(entry)

            line = list_of_files[min_index].readline()
            if line == "":
                list_of_tokens.pop(min_index)
                list_of_files.pop(min_index)
        
            
        # lines = [file.readline() for file in list_of_files]


    #     # with open(index1, 'r') as f1, open(index2, 'r') as f2:
    # # with open('index1.txt', 'r') as f1, open('index2.txt', 'r') as f2:
    #     index1_contents = f1.readlines()
    #     index2_contents = f2.readlines()

    #     sorted1 = sorted(index1_contents)
    #     sorted2 = sorted(index2_contents)

    count1 = count2 = 0
    for line in sorted1:
        if line[count1] < sorted2[count2]:
            merged_index = sorted1[line].split(" ")
            count1 += 1
        else:
            merged_index = sorted2[line].split(" ")
            count2 += 1
    with open('large_index.txt', 'w') as file_out:
        file_out.writelines(merged_index)

if __name__ == "__main__":
    # documents = get_documents("/Users/egatchal/Desktop/Assignments/CS121/DEV", False) # For Pookiebear
    documents = get_documents("/Users/shika/Desktop/DEV", True) # For Jeff
    
    # index = build_index(documents)
    # save_index(index)
    
    merge_indexes("test1.txt", "test2.txt")

    print("END")

    
    # index = build_index(["/Users/egatchal/Desktop/Assignments/CS121/DEV/chenli_ics_uci_edu/0dd51496522b853a3cd23b185ecdd452cb906d3ec82819f2a4c3bce2d39cefe4.json"])
    # save_index(index)
    # print("END")
    # test_query = "cristina lopes"
    # # test_query = "machine learning"
    # # test_query = "ACM"
    # # test_query = "master of software engineering"

    # trimmed_query = query.remove_stopwords(test_query)
    # print("After removing stopwords:", trimmed_query)

    # result = stemming.porter2_stemming_tokens(trimmed_query) # porter2stemming works kinda
    # print("After stemming query words:", result)

        
    # test_list = query.find_token_index_list("index_folder", result)
    # for x in test_list:
    #     print(x)

    # count = 0
    # for k, v in index.items():
    #     if count < 10:
    #         for p in v:
    #             print(f"Token: {k}, Doc_ID: {p.d_id}, Frequency: {p.frequency}, Fields: {p.fields}")
    #     count += 1
    
    # get_stats()