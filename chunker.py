from posting import PostingList, encode_posting
# chonk chonk

def save_index_chunk(index:dict[str, PostingList], indexList:dict[str, str], file1, file2):
    '''
    Saves a string containing page location and token count to to the index.txt file.\n
    Example: {token_exists_in_page} : {token_occurrence_count}
    '''
    with open(file1, "a+") as f:
        f.seek(0)
        f.truncate()
        
        for token, posting_list in index.items():
            entry = f"{token}: "
            
            for post in posting_list.get():
                entry += encode_posting(post)

            entry += "\n"
            f.write(entry)
    
    with open(file2, "a+") as f:
        f.seek(0)
        f.truncate()
        for k, v in indexList.items():
            entry = f"{k}: {v}\n"
            f.write(entry)

def chunk_index(index, index_list, chunk):
    save_index_chunk(index, index_list, f"index{chunk}.txt", f"index{chunk}_list.txt")