Text statistics helpers
#######################

The ``machina.core.text_stats`` module provides small helpers describing the content of a post.

``count_words``
===============

Return the number of whitespace separated words in ``text``.

``count_sentences``
===================

Return a rough count of sentences ending with ``.``, ``!`` or ``?``.

``count_paragraphs``
====================

Return the number of non empty paragraphs separated by blank lines.

``average_word_length``
=======================

Return the average length of the words contained in ``text``.

``longest_word``
================

Return the longest word of ``text`` or an empty string.

``shortest_word``
=================

Return the shortest word of ``text`` or an empty string.

``unique_words``
================

Return the set of lower cased words contained in ``text``.

``word_frequencies``
====================

Return a mapping between lower cased words and their frequency.

``most_common_word``
====================

Return the most frequent lower cased word of ``text`` or ``None``.

``truncate_words``
==================

Return ``text`` limited to ``limit`` words, with ``suffix`` if it was cut.

``reading_time_minutes``
========================

Return the estimated reading time of ``text`` in minutes.

``is_shouting``
===============

Return ``True`` if most letters of ``text`` are upper cased.

