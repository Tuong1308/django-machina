"""Unit tests for ``machina.core.text_stats``."""

import pytest

from machina.core import text_stats


SAMPLE = "Hello world. This is a test! Is it working? Yes it is.\n\nSecond paragraph here."


def test_count_words():
    assert text_stats.count_words(SAMPLE) == 13


def test_count_words_empty():
    assert text_stats.count_words('') == 0


def test_count_sentences():
    assert text_stats.count_sentences(SAMPLE) == 4


def test_count_sentences_empty():
    assert text_stats.count_sentences(None) == 0


def test_count_paragraphs():
    assert text_stats.count_paragraphs(SAMPLE) == 2


def test_count_paragraphs_empty():
    assert text_stats.count_paragraphs('  ') == 0


def test_average_word_length_empty():
    assert text_stats.average_word_length('') == 0.0


def test_average_word_length():
    assert text_stats.average_word_length('ab abcd') == 3.0


def test_longest_word():
    assert text_stats.longest_word('a bbb cc') == 'bbb'


def test_longest_word_empty():
    assert text_stats.longest_word('') == ''


def test_shortest_word():
    assert text_stats.shortest_word('aaa b cc') == 'b'


def test_unique_words():
    assert text_stats.unique_words('A a B') == {'a', 'b'}


def test_word_frequencies():
    assert text_stats.word_frequencies('a A b') == {'a': 2, 'b': 1}


def test_most_common_word():
    assert text_stats.most_common_word('x y y') == 'y'


def test_most_common_word_empty():
    assert text_stats.most_common_word('') is None


def test_truncate_words_short():
    assert text_stats.truncate_words('a b', 5) == 'a b'


def test_truncate_words_long():
    assert text_stats.truncate_words('a b c d', 2) == 'a b...'


def test_reading_time():
    assert text_stats.reading_time_minutes('word ' * 200) == 1.0


def test_is_shouting():
    assert text_stats.is_shouting('THIS IS LOUD')


def test_is_not_shouting():
    assert not text_stats.is_shouting('This is calm text')


def test_is_shouting_short():
    assert not text_stats.is_shouting('HI')


@pytest.mark.parametrize('text, expected', [('a', 1), ('a b', 2), ('a b c', 3), ('', 0)])
def test_count_words_parametrized(text, expected):
    assert text_stats.count_words(text) == expected
