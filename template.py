from utils.helpers import (
    read_file, write_file,
    tokenize_words, apply_merge, count_pairs, top_pairs_by_count, get_pairs,
    build_vocab_index, format_truncated,
)


def train_BPE(file_name, init_vocab, max_merge_count=10, topK=1):
    words = read_file(file_name).split()
    tokens = tokenize_words(words)

    vocabulary = list(init_vocab)
    merges = []

    for _ in range(max_merge_count):
        pair_counts = count_pairs(tokens)
        if not pair_counts:
            break

        top_k_candidates = top_pairs_by_count(pair_counts, topK)

        selected = None
        for c in top_k_candidates:
            if (c[0] + c[1]).startswith('_'):
                selected = c
                break
        if selected is None:
            for c in top_k_candidates:
                if (c[0] + c[1]).endswith('_'):
                    selected = c
                    break
        if selected is None:
            selected = top_k_candidates[0]

        merges.append(selected)
        vocabulary.append(selected[0] + selected[1])
        tokens = apply_merge(tokens, selected[0], selected[1])

    return merges, vocabulary


def test_BPE(file_name, merges, vocabulary):
    words = read_file(file_name).split()
    tokens = tokenize_words(words)
    current_pairs = get_pairs(tokens)

    while True:
        applied = False
        for merge in merges:
            a, b = merge[0], merge[1]
            if (a, b) in current_pairs:
                tokens = apply_merge(tokens, a, b)
                current_pairs = get_pairs(tokens)
                applied = True
                break
        if not applied:
            break

    tokenized_corpus = [t for token in tokens for t in token]
    input_ids = [build_vocab_index(vocabulary)[t] for t in tokenized_corpus]

    return tokenized_corpus, input_ids


if __name__ == "__main__":
    init_vocab = list(
        "abcçdefgğhıijklmnoöprsştuüvyzqwx"
        "ABCÇDEFGĞHIİJKLMNOÖPRSŞTUÜVYZQWX"
        "0123456789"
        ".,;:!?\"'()[]{}<>-_=/+*%<>^~@#$&|\\`"
    )
    init_vocab.sort()

    # ------------------------------------------------------------
    # You can use the following configurations to test your code:
    # ------------------------------------------------------------

    configs = [
        ("train.txt", "test.txt", 10, 1, "myoutput.txt"),
        ("train.txt", "test.txt", 20, 3, "myoutput.txt"),
        ("train1.txt", "test1.txt", 250, 1, "myoutput1.txt"),
        ("train1.txt", "test1.txt", 250, 5, "myoutput1.txt"),
        ("train1.txt", "test1.txt", 250, 10, "myoutput1.txt"),
        ("train2.txt", "test2.txt", 250, 1, "myoutput2.txt"),
        ("train2.txt", "test2.txt", 250, 5, "myoutput2.txt"),
        ("train2.txt", "test2.txt", 250, 10, "myoutput2.txt"),
    ]

    for filename in ["myoutput.txt", "myoutput1.txt", "myoutput2.txt"]:
        write_file(filename, "")

    for i, (train_file, test_file, max_merges, top_k, out_file) in enumerate(configs, 1):
        print(f"Running Configuration {i}: {train_file} -> {out_file}...")

        merges, vocab = train_BPE(train_file, init_vocab, max_merge_count=max_merges, topK=top_k)
        tokenized, ids = test_BPE(test_file, merges, vocab)

        output = (
            f"----- Configuration {i}: Testing with {train_file} and {test_file}: maxMerge={max_merges}, topK={top_k} -----\n"
            f"Merge List:\n{format_truncated(merges)}\n"
            f"\nUpdated Vocabulary:\n{format_truncated(vocab)}\n"
            f"\nTokenized Corpus:\n{format_truncated(tokenized)}\n"
            f"\nInput IDs:\n{format_truncated(ids)}\n"
            f"\nToken Count: {len(tokenized)}\n"
            f"\n{'=' * 50}\n\n"
        )
        write_file(out_file, output, append=True)
