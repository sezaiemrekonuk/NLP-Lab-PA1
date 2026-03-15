import os

# Helpers for better code readability

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()

# helper for make "open" function easier to use
def write_file(file_path, content, append=False):
    os.makedirs(os.path.dirname(file_path), exist_ok=True) if os.path.dirname(file_path) else None
    mode = 'a' if append else 'w'
    with open(file_path, mode, encoding='utf-8') as file:
        file.write(content)

# tokenize words by adding _ to the beginning and end of the word
def tokenize_words(words):
    return [list('_' + w + '_') for w in words]

# apply merge to tokens by adding the merged token to the result
def apply_merge(tokens, a, b):
    # start with an empty list
    result = []

    # iterate over each token
    for token in tokens:
        new_token = []
        i = 0

        # iterate over each character in the token
        while i < len(token):
            # if the current character and the next character are the same as a and b, add the merged token to the result
            if i < len(token) - 1 and token[i] == a and token[i + 1] == b:
                new_token.append(a + b)
                i += 2
            # otherwise, add the current character to the result
            else:
                new_token.append(token[i])
                i += 1
        result.append(new_token)
    return result

# count pairs of characters in the tokens
def count_pairs(tokens):
    pair_counts = {}
    for token in tokens:
        for i in range(len(token) - 1):
            # a pair is a tuple of the current character and the next character
            pair = (token[i], token[i + 1])
            pair_counts[pair] = pair_counts.get(pair, 0) + 1
    return pair_counts

# return the top_k pairs by count
def top_pairs_by_count(pair_counts, top_k):
    # sort the pairs by count descending, then by the length of the merged token, then by the merged token ascending
    candidates = [(a, b, cnt) for (a, b), cnt in pair_counts.items()]

    # lambda fn for sorting
    candidates.sort(key=lambda x: (-x[2], len(x[0] + x[1]), x[0] + x[1]))
    return candidates[:top_k]

# get all pairs of characters in the tokens
def get_pairs(tokens):
    pairs = set()
    for token in tokens:
        for i in range(len(token) - 1):
            pairs.add((token[i], token[i + 1]))
    return pairs

# build a vocabulary index
def build_vocab_index(vocabulary):
    vocab_index = {}
    for i, v in enumerate(vocabulary):
        if v not in vocab_index:
            vocab_index[v] = i
    return vocab_index

# format a list to a string
def format_truncated(lst):
    if len(lst) > 100:
        return f"{lst[:50]} ... {lst[-50:]}"
    return str(lst)
