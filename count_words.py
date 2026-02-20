def count_unique_words(filename):
    word_dict = {}
    special_chars = ".,';?!\n"
    with open(filename) as f:
        for line in f:
            line = line.lower()
            for c in special_chars:
                line = line.replace(c, "") # remove special chard
            words = line.split(" ")
            for word in words:
                if len(word) < 5:
                    continue
                if word not in word_dict:
                    word_dict[word] = 1
                else:
                    word_dict[word] = word_dict[word] + 1
    return word_dict

def get_most_frequent_words(word_dict):
    common_words = []
    frequencies = list(word_dict.values())
    frequencies.sort(reverse=True)
    frequencies = frequencies[:10]
    for freq in frequencies:
        for key, value in word_dict.items():
            if freq == value:
                common_words.append(f"{key}: {value}")
                word_dict.pop(key)
    return common_words


print("Unique words in Great Gatsby:", len(count_unique_words("book.txt")))
unique_words = count_unique_words("book.txt")
print(get_most_frequent_words(unique_words))

