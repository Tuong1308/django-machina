from django.utils.encoding import smart_str
from markdown2 import markdown as _markdown


def markdown(text, **kwargs):
    return smart_str(_markdown(text, **kwargs).strip())


def markdown_word_count(text, **kwargs):
    """ Return the number of words of the rendered text, markup excluded. """
    import re
    from .text_stats import count_words
    rendered = markdown(text or '', **kwargs)
    return count_words(re.sub(r'<[^>]+>', ' ', rendered))
