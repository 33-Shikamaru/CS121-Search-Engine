import re
from nltk.stem import WordNetLemmatizer
lemmatizer = WordNetLemmatizer()
def porter_stemming(word):
    # part 1
    part1_string = word

    if re.search(r'sses$', word):
        part1_string = re.sub(r'sses$', "ss", word)
    
    if re.search(r'[^aeiou]s$', word):
        part1_string = re.sub(r's$', "", word)
    
    if re.search(r'ied$|ies$', word):
        if re.match('^.ied$|^.ies$', word):
            part1_string = re.sub(r'ied$|ies', "ie", word)
        else:
            part1_string = re.sub(r'ied$|ies', "i", word) 
    
    if re.search(r'ss$|us$', word):
        part1_string = word

    # part 2
    final_string = part1_string
    
    if re.search(r'eed$|eedly$', part1_string):
        if re.search(r'[aeiou].*(?=eed$|eedly$)', part1_string):
            final_string = re.sub(r'eed$|eedly$', 'ee', part1_string)
    
    elif re.search(r'[aeiou].*(?=ed$|edly$|ing$|ingly$)', part1_string):
        final_string = re.sub(r'ed$|edly$|ing$|ingly$', '', part1_string)
        if re.search(r'at$|bl$|iz$', final_string) or len(final_string) < 4:
            final_string += "e"
        if re.search(r'([a-z])\1$', final_string) and final_string[-2:] not in set(["ll","ss","zz"]):
            final_string = final_string[:-1]

    return final_string

def hybrid_stemming(token, length_thershold = 10):
    if re.search("[-\.]", token):
        lemmatizer 
        

def porter_stemming_tokens(tokens):
    return [porter_stemming(token) for token in tokens]


if __name__ ==  "__main__":
    tokens = ["stresses", "gaps", "gas", "ties", "cries", "stress", "agreed", "feed", "fished", "pirating", "falling", "dripping", "hoping"]
    print(porter_stemming_tokens(tokens))