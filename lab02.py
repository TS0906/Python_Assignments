
def read_json_file(filename):
    text_to_index = {}
    with open(filename, 'r', encoding='utf-8') as file:
        content = file.read()
        words = content.split()
        for word in words:
            text_to_index[word] = text_to_index.get(word, 0) + 1
    return text_to_index
data = read_json_file('vn72.json')
print(data)  
