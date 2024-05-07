import re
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
    if re.search(r'[aeiou].*(?=eed$|eedly$)', part1_string):
        final_string = re.sub(r'eed$|eedly$', 'ee', part1_string)
    if re.search(r'[aeiou].*(?=ed$|edly$|ing$|ingly$)', part1_string):
        final_string = re.sub(r'ed$|edly$|ing$|ingly$', '', part1_string)
        if re.search(r'at$|bl$|iz$', final_string) or len(final_string) < 4:
            final_string += "e"
        if re.search(r'([a-z])\1$', final_string) and final_string[-2:] not in set(["ll","ss","zz"]):
            final_string = final_string[:-1]
    print(final_string)

if __name__ ==  "__main__":
    # porter_stemming("gas")
    # porter_stemming("compass")
    # porter_stemming("processes")
    # porter_stemming("ties")
    # porter_stemming("cries")
    porter_stemming("agreed")
    porter_stemming("goateedly")
    porter_stemming("fished")
    porter_stemming("pirating")
    porter_stemming("calling")
    porter_stemming("ableness")
    porter_stemming("assessing")