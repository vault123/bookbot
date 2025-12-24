def get_num_words(book_text):
    return len(book_text.split())

def get_char_count(book_text):
    chars = []

    for char in book_text:
        low = char.lower()
        found = False

        for char_dict in chars:
            if char_dict["name"] == low:
                char_dict["count"] += 1
                found = True
                break

        if not found:
            chars.append({"name": low, "count": 1})

    return chars