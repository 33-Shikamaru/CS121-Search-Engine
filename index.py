import os
from parse import parse_document, compute_token_frequencies, compute_token_frequencies2
import stemming
from important_text import get_tokens_with_tags, get_text_from_json, get_tokens_without_tags
import pickle_storing
import query
from posting import Posting, PostingList, encode_posting, decode_posting, decode_posting_list
from math import log
from chunker import chunk_index
id_to_document = dict()

# returns list of batches
def get_batches(documents, num_batches = 3):
    docs_len = len(documents)
    base_size = docs_len // num_batches
    remainder = docs_len % num_batches
    
    batches = []
    start_index = 0
    
    for i in range(num_batches):
        batch_size = base_size + (1 if i < remainder else 0)
        batch = documents[start_index:start_index + batch_size]
        batches.append(batch)
        start_index += batch_size
        
    return batches

def build_index(documents, batch_size):
    '''Builds an inverted index from list of documents and returns a dict of updated information.'''
    chunk = 1
    id_to_document = dict()
    index = dict()
                                                        
                                            # get batch of documents
                                                # check if batch is empty if true then exit
                                                # run parser and stemmer
                                            # If batch is finished save the chunk
                                            # create final index
                                            
                                            # 1. get a batch of documents
                                            # 2. parse and stem batch, and add into index
                                            # 3. save index onto disk (index1.txt)
                                            # 4. clear index
        
    
    batch_list = get_batches(documents, batch_size)
    n = 1
    for batch in batch_list:
        for d in batch:
            id_to_document[n] = d 
            text = get_text_from_json(d)
            stemmed_tokens = get_tokens_without_tags(text)
            stemmed_token_tags_dict = get_tokens_with_tags(text)
            stemmed_tokens = compute_token_frequencies(stemmed_tokens)
            
            for k, v in stemmed_tokens.items():
                if k not in index:
                    index[k] = PostingList()
                if k in stemmed_token_tags_dict:
                    index[k].add(Posting(n, v[0], stemmed_token_tags_dict[k], v[1]))
                else:
                    index[k].add(Posting(n, v[0], set(), v[1]))
            
            print(f"Document #: {n}, Document: {d}, Tokens: {len(index)}")
            n += 1
            
        index = dict(sorted(index.items()))
        chunk_index(index, id_to_document, chunk)
        index.clear()
        id_to_document.clear()
        chunk += 1
    
    merge_indexes(chunk-1, len(documents))
    
    # return index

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

def write_tf_idf(file, file_out, len_of_docs):
    file_out.seek(0)
    value = file_out.readline()
    line = value.split(":", 1)
    token = line[0]
    postings_list = line[1]
    postings_list = decode_posting_list(postings_list)
    len_of_postings = len(postings_list.get())
    
    file.write(f"{token}: ")
    
    for posting in postings_list.get():
        tf = 1 + log(posting.frequency)
        idf = log(len_of_docs/len_of_postings)
        tf_idf = tf * idf
        posting.tf_idf = tf_idf
        file.write(encode_posting(posting))
    
    file.write("\n")

def merge_indexes(batches, len_of_docs) -> None:
    list_of_files = []
    list_of_files_index = []
    for i in range(batches):
        list_of_files.append(open(f"index{i+1}.txt"))
        list_of_files_index.append(open(f"index{i+1}_list.txt"))

    files_to_close = list(list_of_files)
    list_of_tokens = []    
    for index in list_of_files:
        value = index.readline()
        line = value.split(":",1)
        token = line[0]
        posting_list = line[1]
        list_of_tokens.append((token,posting_list))
    with open('index_seek.txt', 'a+') as seek_file:
        with open('index.txt', 'a+') as file:
            with open('entry.txt', 'w+') as file_out:
                file.seek(0)
                file.truncate()

                file_out.seek(0)
                file_out.truncate()

                seek_file.seek(0)
                seek_file.truncate(0)


                last_token = None

                while(list_of_files):
                    current_position = file_out.tell()
                    min_token, min_index = list_of_tokens[0], 0
                    length = len(list_of_tokens)

                    for i in range(1, length):
                        value = list_of_tokens[i]
                        if value[0] < min_token[0]:
                            min_token, min_index = value, i  
                    
                    if last_token and last_token == min_token[0]: # same token
                        file_out.seek(current_position-1)
                        file_out.write(min_token[1].strip())
                    else: # new token
                        if last_token:
                            seek_file.write(f"{last_token}: {file.tell()}\n")
                            write_tf_idf(file, file_out, len_of_docs)
                            file_out.seek(0)
                            file_out.truncate()
                        entry = f"{min_token[0]}: {min_token[1].strip()}\n"
                        file_out.write(entry) # write the new entry
                    
                    last_token = min_token[0]
                    value = list_of_files[min_index].readline()

                    if value == "":
                        list_of_tokens.pop(min_index)
                        list_of_files[min_index].close()
                        list_of_files.pop(min_index)
                    else:
                        line = value.split(":",1)
                        token = line[0]
                        posting_list = line[1]
                        list_of_tokens[min_index] = (token, posting_list)
    
    with open("index_list.txt", "a+") as f:
        f.seek(0)
        f.truncate()
        
        count = 1
        for file in list_of_files_index:
            line = file.readline()
            while(line):
                f.write(f"{count}:{line.split(":", 1)[1]}")
                line = file.readline()
                count += 1
            file.close()

    


# this needs some work 
def binary_search(tokens, text_file="index.txt"):
    locations = {}

    with open(text_file, 'r') as f:
        for token in tokens:
            f.seek(0, 0)  # Move to the beginning of the file
            file_size = f.seek(0, 2)  # Move to the end of the file and get the file size

            min_pos = 0
            max_pos = file_size

            while min_pos <= max_pos:
                mid_pos = (min_pos + max_pos) // 2
                f.seek(mid_pos)

                # Move to the start of the next line to read a full line
                if mid_pos > 0:
                    f.seek(mid_pos - 1)  # Move one byte back
                    f.readline()  # Skip the partial line

                line = f.readline().split(':', 1)[0]

                print(line)

                if line == token:
                    locations[token] = f.tell() - len(line) - 1
                    break
                elif line[0] < token[0]:
                    min_pos = f.tell() 
                else:
                    max_pos = mid_pos - 1

            if token not in locations:
                locations[token] = -1

    return locations
        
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


if __name__ == "__main__":
    documents = get_documents("/Users/egatchal/Desktop/Assignments/CS121/DEV", False) # For Pookiebear
    # documents = get_documents("/Users/shika/Desktop/DEV", True) # For Jeff
    # documents = get_documents("/Users/hearty/Assignment3_CS_121/Assignment3/DEV", True) # harpy
    
    build_index(documents, 4)
    print("END")

    # result = binary_search(["software", "machine", "0"])
    # print("print result", result)
    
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