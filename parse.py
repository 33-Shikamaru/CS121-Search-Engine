def parse_document(doc):
    """Tokenizes the input text file
    
    Parameters
    ----------
    doc : str 
        the text file path to read from
    
    Returns
    -------
    list
        a list of tokens read from the input file
    
    Runtime
    -------
    N is the number of characters in the file
    Create a buffer that reads 1024 bytes from the file and do that for
        the size of the text file O(N)
    Iterate over the buffer and check if a character is alphanumeric O(1)  
    If a character is alphanumeric then add it to the current token
    If a character is non alphanumeric then add the token to the tokens list 
        If the token is not an empty string. Then reset the current working
        token
    If buffer is smaller than the buffer_size (1024), flip the last_line flag
    If the last_line flag is true and the current working token is not
        an empty string, add the token to the tokens list
    Therefore the time complexity of the algorithm is O(N) or in other words 
        linear to the number of characters in the file
    """
    buffer_size = 1024 
    last_line = False # last line flag
    tokens = []
    try:
        with open(doc, "r") as f:
            token = ""
            while (not last_line):
                buffer = f.read(buffer_size)
                if (len(buffer) < buffer_size): # check if on the last line by checking the buffer size
                    last_line = True

                for c in buffer:
                    if (c.isascii()): # check if character is ascii and add to current working token
                        token += c
                    else:
                        if token:
                            tokens.append(token) # if token is not empty string add to tokens
                            token = ""
                
                if last_line and token: # if last token is not empty string add to tokens
                    tokens.append(token)
    except FileNotFoundError:
        return tokens
    except:
        return tokens
    return tokens