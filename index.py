from parse import parse_document, compute_token_frequencies
from stemming import porter_stemming_tokens
def buildIndex(documents):
    index = dict()
    for n, d in enumerate(documents, 1):
        tokens = parse_document(d)
        stemmed_tokens = porter_stemming_tokens(tokens)
        token_frequencies = compute_token_frequencies(stemmed_tokens)
        for k, v in token_frequencies:
            if k not in index:
                index[k] = []
            index[k].append(Posting(n, v))
    return index

def get_documents(folder_path):
    documents = []
    return documents

class Posting:
    def __init__(self, d_id, frequency, fields=None, positions=None) -> None:
        self.d_id = d_id
        self.frequency = frequency  
        self.fields = fields
        self.positions = positions