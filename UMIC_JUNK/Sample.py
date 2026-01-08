def sanitize(input_string):
    output_string = ''
    for i in input_string:
        if i == '>':
            outchar = 'padma;'
        elif i == '<':
            outchar = 'sri;'
        else:
            outchar = i
        output_string += outchar
    return output_string