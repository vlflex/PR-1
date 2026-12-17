from text_utils import char_count, is_empty, word_count


def test_word_count_counts_words_separated_by_whitespace() -> None:
    assert word_count("one two\nthree") == 3


def test_word_count_returns_zero_for_empty_text() -> None:
    assert word_count("") == 0


def test_char_count_counts_all_characters() -> None:
    assert char_count("Parkly!") == 7


def test_is_empty_recognizes_empty_and_whitespace_strings() -> None:
    assert is_empty("") is True
    assert is_empty(" \n\t") is True


def test_is_empty_returns_false_for_nonempty_text() -> None:
    assert is_empty("hello") is False