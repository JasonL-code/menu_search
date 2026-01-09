def clean_texts(raw_text):
    lines = raw_text.split('\n')

    clean_lines = []
    for line in lines:
        line = line.strip()
        if line:
            clean_lines.append(line)

    text = '\n'.join(clean_lines).lower()
    #print(text)
    #clean spaces
    lines = text.split('\n')
    return lines
