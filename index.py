import os
from parse import parse_document, compute_token_frequencies, compute_token_frequencies2
import stemming
from important_text import get_tokens_with_tags, get_text_from_json, get_tokens_without_tags
import pickle_storing

id_to_document = dict()

def build_index(documents):
    index = dict()
    for n, d in enumerate(documents, 1):
        id_to_document[n] = d 
        text = get_text_from_json(d)
        tokens = get_tokens_with_tags(text)
        stemmed_tokens = stemming.hybird_stemming_tokens(tokens)
        token_frequencies = compute_token_frequencies(stemmed_tokens)
        for k, v in token_frequencies.items():
            if k not in index:
                index[k] = []
            index[k].append(Posting(n, v[0], v[1]))
        print(f"Document #: {n}, Document: {d}, Tokens: {len(index)}")
    return index

def build_index2(documents):
    index = dict()
    for n, d in enumerate(documents, 1):
        id_to_document[n] = d 
        text = get_text_from_json(d)
        tokens = get_tokens_without_tags(text)
        stemmed_tokens = stemming.porter2_stemming_tokens(tokens)
        token_frequencies = compute_token_frequencies2(stemmed_tokens)
        for k, v in token_frequencies.items():
            if k not in index:
                index[k] = []
            index[k].append(Posting(n, v))
        print(f"Document #: {n}, Document: {d}, Tokens: {len(index)}")
    return index

def get_documents(folder_path, flag = True, file_count = 10):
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
    p1 = pickle_storing.load_pickled_data("index_data.pickle")
    p2 = pickle_storing.load_pickled_data("id_doc_data.pickle")

    print("Number of Indexed Documents:", len(p2))
    print("Number of Unique Words:", len(p1))
    print("Size of Index (in Kilobytes):", pickle_storing.get_pickle_file_size("index_data.pickle"))

class Posting:
    def __init__(self, d_id, frequency, fields=None, positions=None) -> None:
        self.d_id = d_id
        self.frequency = frequency  
        self.fields = fields
        self.positions = positions

if __name__ == "__main__":
    # documents = get_documents("/Users/einargatchalian/Desktop/CS121/Assignment3/DEV", False) # For Pookiebear
    documents = get_documents("/Users/egatchal/Desktop/Assignments/CS121/Assignment3/DEV", False) # For Jeff
    
    index = build_index2(documents)
    pickle_storing.pickle_data(index, "index_data.pickle")
    pickle_storing.pickle_data(id_to_document, "id_doc_data.pickle")
    
    get_stats()
    print("END")

    # count = 0
    # for k, v in index.items():
    #     if count < 10:
    #         for p in v:
    #             print(f"Token: {k}, Doc_ID: {p.d_id}, Frequency: {p.frequency}, Fields: {p.fields}")
    #     count += 1
    
    # get_stats()