from posting import PostingList
# input is a list of LISTS of doc_ids that different tokens appears in
def intersect_query_terms(query_postings):
    '''Returns a set of documents that the query terms have in common.'''
    result = dict()
    
    if not query_postings:
        return result

    # find smallest set and remove it from the list
    min_index = min(range(len(query_postings)), key=lambda i: len(query_postings[i][1].get()))
    min_list = query_postings[min_index][1].get() # list of postings

    for posting in min_list:
        if posting.d_id not in result:
            result[posting.d_id] = PostingList()
        result[posting.d_id].add(posting)
    
    if len(query_postings) == 1:
        return result
    
    for i, data in enumerate(query_postings):
        k = data[0]
        v = data[1]
        
        if i == min_index:
            continue

        posting_list = v.get()
  
        index1 = 0
        index2 = 0

        while index1 < len(min_list) and index2 < len(posting_list):
            id1 = min_list[index1].d_id
            id2 = posting_list[index2].d_id
            if id1 == id2:
                result[id2].add(posting_list[index2])
                index1 += 1
                index2 += 1
            elif id1 < id2:
                result.pop(id1)
                min_list.pop(index1)
            else:
                index2 += 1
    
    return result
                

# Testing:

if __name__ == "__main__":
    
    query_postings1 = [[1,2,3,4,5,6,7,8], [3,5,9], [2,3,5,9,4]]
    intersect_postings1 = intersect_query_terms(query_postings1)
    print(intersect_postings1) # [3,5]
    
    query_postings2 = [[10, 11, 12, 13], [11, 14, 15], [10, 11, 16]]
    intersect_postings2 = intersect_query_terms(query_postings2)
    print(intersect_postings2) # [11]
    
    query_postings3 = [[20, 21, 22, 23], [21, 22, 24, 25], [20, 21, 22, 23, 26]]
    intersect_postings3 = intersect_query_terms(query_postings3)
    print(intersect_postings3) # [21,22]
    
    query_postings4 = [[30, 31, 32], [31, 33, 34], [31, 32, 35]]
    intersect_postings4 = intersect_query_terms(query_postings4)
    print(intersect_postings4) # [31]
    
    query_postings5 = [[40, 41, 42, 43, 44], [42, 43, 45, 46], [41, 42, 43, 47]]
    intersect_postings5 = intersect_query_terms(query_postings5)
    print(intersect_postings5) # [42,43]
    


    
