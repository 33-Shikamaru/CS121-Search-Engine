from parse import parse_document

def buildIndex(documents):
    index = dict()
    for n, d in enumerate(documents, 1):
        tokens = parse_document(d)
        for t in tokens:
            if t not in index:
                index[t] = []
            index[t].append(n)
    return index