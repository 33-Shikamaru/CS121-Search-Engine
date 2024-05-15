def intersect_query_terms(query_list):
    sorted_query_list = sorted(query_list, key=len) # sorts query_list by size

    if sorted_query_list:
        intersection_result = sorted_query_list[0]
        
        # iterate through the remaining sets and update the intersection result
        for query in sorted_query_list[1:]:
            intersection_result = intersection_result.intersection(query)
    else:
        intersection_result = set()
        
    return intersection_result
    
''' 
Example Usage:
        apples = {1,2,3,4,5,6,7,8}
        oranges = {3,5,9}
        pears = {2,3,5,9,4}
        
Testing:
    query_postings = [{1,2,3,4,5,6,7,8}, {3,5,9}, {2,3,5,9,4}]
    intersect_postings = intersect_query_terms(query_postings)
    print(intersect_postings) --> {3,5}
'''
    
