def lexer(source_code):
    token = []
    current = ""
    i = 0
    while i < len(source_code):
        char = source_code[i]
        if i+1 < len(source_code) and source_code[i:i+2] in ("==","<=",">=","!=","&&","||"):
            token.append(source_code[i:i+2])
            i += 2
        else :
            if char.isalnum() or char =='_':
                current = current + char
            else :
                if current:
                    token.append(current)
                    current = ""
                if char.strip():
                    token.append(char)
            i += 1

    if current:
        token.append(current)
    return token
