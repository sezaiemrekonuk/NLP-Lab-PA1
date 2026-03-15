import os

# Helpers for better code readability

def read_file(file_path):
    with open(file_path, 'r', encoding='utf-8') as file:
        return file.read()


def write_file(file_path, content, append=False):
    os.makedirs(os.path.dirname(file_path), exist_ok=True) if os.path.dirname(file_path) else None
    mode = 'a' if append else 'w'
    with open(file_path, mode, encoding='utf-8') as file:
        file.write(content)


def tokenize_words(words):
    return [list('_' + w + '_') for w in words]


def apply_merge(tokens, a, b):
    result = []
    for token in tokens:
        new_token = []
        i = 0
        while i < len(token):
            if i < len(token) - 1 and token[i] == a and token[i + 1] == b:
                new_token.append(a + b)
                i += 2
            else:
                new_token.append(token[i])
                i += 1
        result.append(new_token)
    return result


def count_pairs(tokens):
    pair_counts = {}
    for token in tokens:
        for i in range(len(token) - 1):
            pair = (token[i], token[i + 1])
            pair_counts[pair] = pair_counts.get(pair, 0) + 1
    return pair_counts


def top_pairs_by_count(pair_counts, top_k):
    """Return top_k pairs as (a, b, count) sorted by count desc, then len(merged), then merged."""
    candidates = [(a, b, cnt) for (a, b), cnt in pair_counts.items()]
    candidates.sort(key=lambda x: (-x[2], len(x[0] + x[1]), x[0] + x[1]))
    return candidates[:top_k]


def get_pairs(tokens):
    pairs = set()
    for token in tokens:
        for i in range(len(token) - 1):
            pairs.add((token[i], token[i + 1]))
    return pairs


def build_vocab_index(vocabulary):
    vocab_index = {}
    for i, v in enumerate(vocabulary):
        if v not in vocab_index:
            vocab_index[v] = i
    return vocab_index


def format_truncated(lst):
    if len(lst) > 100:
        return f"{lst[:50]} ... {lst[-50:]}"
    return str(lst)
