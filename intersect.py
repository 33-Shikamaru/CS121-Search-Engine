def intersect_query_terms(query_list):
    '''Returns a set of documents that the query terms have in common.'''
    if not query_list:
        return set()
    
    min_set = query_list[0]
    for posting in query_list:
        if len(posting) < len(min_set):
            min_set = posting

    intersection_result = min_set
    
    # iterate through the remaining sets and update the intersection result
    for posting in query_list:
        if posting != min_set:
            intersection_result.intersection_update(posting)

    return intersection_result
    
# Testing:

if __name__ == "__main__":
    
    query_postings1 = [{1,2,3,4,5,6,7,8}, {3,5,9}, {2,3,5,9,4}]
    intersect_postings1 = intersect_query_terms(query_postings1)
    print(intersect_postings1) # {3,5}
    
    query_postings2 = [{10, 11, 12, 13}, {11, 14, 15}, {10, 11, 16}]
    intersect_postings2 = intersect_query_terms(query_postings2)
    print(intersect_postings2) # {11}
    
    query_postings3 = [{20, 21, 22, 23}, {21, 22, 24, 25}, {20, 21, 22, 23, 26}]
    intersect_postings3 = intersect_query_terms(query_postings3)
    print(intersect_postings3) # {21,22}
    
    query_postings4 = [{30, 31, 32}, {31, 33, 34}, {31, 32, 35}]
    intersect_postings4 = intersect_query_terms(query_postings4)
    print(intersect_postings4) # {31}
    
    query_postings5 = [{40, 41, 42, 43, 44}, {42, 43, 45, 46}, {41, 42, 43, 47}]
    intersect_postings5 = intersect_query_terms(query_postings5)
    print(intersect_postings5) # {42,43}
    


    
