# input is a list of LISTS of doc_ids that different tokens appears in
def intersect_query_terms(doc_ID_list):
    '''Returns a set of documents that the query terms have in common.'''
    if not doc_ID_list:
        return []
    
     # find smallest set and remove it from the list
    min_list = min(doc_ID_list, key=len)
    doc_ID_list.remove(min_list)
    
    for doc_list in doc_ID_list:
        intersect_list = []
  
        index1 = 0
        index2 = 0

        while index1 < len(min_list) and index2 < len(doc_list):
            if min_list[index1] == doc_list[index2]:
                intersect_list.append(min_list[index1])
                index1 += 1
                index2 += 1
            elif min_list[index1] < doc_list[index2]:
                index1 += 1
            else: # (min_set[index1] > doc_set[index2]):
                index2 += 1
                
        min_list = intersect_list
                
    return min_list
                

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
    


    
