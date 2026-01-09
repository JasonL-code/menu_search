def search_for_matches(meal,lines):
    matches = [] #save the name of returned meals

    for line in lines:
        if meal in line:
            matches.append(line)
    return matches
