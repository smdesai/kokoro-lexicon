#!/usr/bin/env python3
"""Generate us_lexicon_cache.json from us_gold.json and us_silver.json.

The lexicon cache is the phoneme dictionary consumed by the Kokoro TTS pipeline.
Entries are filtered to only include phonemes present in the Kokoro vocabulary.

Gold entries take priority over silver entries. For gold entries with multiple
pronunciation variants (e.g. noun vs verb), the DEFAULT variant is used.

Usage:
    python generate_lexicon_cache.py
"""

import json


def phoneme_string_to_list(s):
    """Split a phoneme string into individual phoneme characters."""
    return list(s)


def resolve_gold_entry(v):
    """Extract the DEFAULT pronunciation from a gold entry."""
    if isinstance(v, str):
        return v
    if isinstance(v, dict):
        if "DEFAULT" in v and v["DEFAULT"] is not None:
            return v["DEFAULT"]
        if "None" in v and v["None"] is not None:
            return v["None"]
        for val in v.values():
            if val is not None:
                return val
    return None


def main():
    with open("us_gold.json") as f:
        gold = json.load(f)
    with open("us_silver.json") as f:
        silver = json.load(f)
    with open("vocab_index.json") as f:
        kokoro_vocab = set(json.load(f)["vocab"].keys())

    lower = {}
    case_sensitive = {}

    # Add silver entries first (lower priority)
    for word, pron in silver.items():
        tokens = phoneme_string_to_list(pron)
        filtered = [t for t in tokens if t in kokoro_vocab]
        if filtered:
            lower[word.lower()] = filtered

    # Add gold entries (override silver)
    for word, val in gold.items():
        pron = resolve_gold_entry(val)
        if pron is None:
            continue
        tokens = phoneme_string_to_list(pron)
        filtered = [t for t in tokens if t in kokoro_vocab]
        if not filtered:
            continue

        lower_word = word.lower()
        lower[lower_word] = filtered

        if word != lower_word:
            case_sensitive[word] = filtered

    print(f"Lower entries: {len(lower)}")
    print(f"Case-sensitive entries: {len(case_sensitive)}")

    payload = {"lower": lower, "caseSensitive": case_sensitive}
    with open("us_lexicon_cache.json", "w") as f:
        json.dump(payload, f, ensure_ascii=False, separators=(",", ":"))
    print("Wrote us_lexicon_cache.json")


if __name__ == "__main__":
    main()
