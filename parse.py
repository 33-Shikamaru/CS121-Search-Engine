# tokenize the document
def is_alnum(character):
    val = ord(character)
    if (97 <= val <= 122) or (48 <= val <= 57):
        return True
    else:
        return False
    
def parse_document(doc):
    tokens = {}
    token = ""
    
    with open(doc, "r", encoding = "utf-8") as file:
        while True:
            buffer = file.read(1024)
            if not buffer:
                break
        
            for ch in buffer:
                ch = ch.lower()
                
                if is_alnum(ch):
                    token += ch
                else:
                    if token: # only add to tokens if not an empty string
                        tokens.add(token)
                        token = "" # reset empty string
                        
    return tokens