from parse import parse_document

def buildIndex(documents):
    index = dict()
    for n, d in enumerate(documents, 1):
        tokens = parse_document(d)
        for t in tokens:
            if t not in index:
                index[t] = []
            index[t].append(Posting(n, d))
    return index

class Posting:
    def __init__(self, d_id, document) -> None:
        self.d_id = d_id
        self.document = document