"""
    Text statistics helpers
    =======================

    Small, dependency free helpers used to describe the content of forum posts.

"""

import re


def count_words(text):
    """Return the number of whitespace separated words in ``text``."""
    if not text:
        return 0
    return len(text.split())


def count_sentences(text):
    """Return a rough count of sentences ending with ``.``, ``!`` or ``?``."""
    if not text:
        return 0
    return len([s for s in re.split(r'[.!?]+', text) if s.strip()])


def count_paragraphs(text):
    """Return the number of non empty paragraphs separated by blank lines."""
    if not text:
        return 0
    return len([p for p in re.split(r'\n\s*\n', text) if p.strip()])


def average_word_length(text):
    """Return the average length of the words contained in ``text``."""
    words = text.split() if text else []
    if not words:
        return 0.0
    return sum(len(w) for w in words) / len(words)


def longest_word(text):
    """Return the longest word of ``text`` or an empty string."""
    words = text.split() if text else []
    return max(words, key=len) if words else ''


def shortest_word(text):
    """Return the shortest word of ``text`` or an empty string."""
    words = text.split() if text else []
    return min(words, key=len) if words else ''


def unique_words(text):
    """Return the set of lower cased words contained in ``text``."""
    return {w.lower() for w in text.split()} if text else set()


def word_frequencies(text):
    """Return a mapping between lower cased words and their frequency."""
    frequencies = {}
    for word in (text.split() if text else []):
        key = word.lower()
        frequencies[key] = frequencies.get(key, 0) + 1
    return frequencies


def most_common_word(text):
    """Return the most frequent lower cased word of ``text`` or ``None``."""
    frequencies = word_frequencies(text)
    if not frequencies:
        return None
    return max(sorted(frequencies), key=frequencies.get)


def truncate_words(text, limit, suffix='...'):
    """Return ``text`` limited to ``limit`` words, with ``suffix`` if it was cut."""
    words = text.split() if text else []
    if len(words) <= limit:
        return ' '.join(words)
    return ' '.join(words[:limit]) + suffix


def reading_time_minutes(text, words_per_minute=200):
    """Return the estimated reading time of ``text`` in minutes."""
    return count_words(text) / words_per_minute


def is_shouting(text):
    """Return ``True`` if most letters of ``text`` are upper cased."""
    letters = [c for c in (text or '') if c.isalpha()]
    if len(letters) < 8:
        return False
    return sum(1 for c in letters if c.isupper()) / len(letters) > 0.8
