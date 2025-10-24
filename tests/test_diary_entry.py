from lib.diary_entry import *
import pytest

# Test that diary entry is initialised

def test_diary_entry_initialisation():
    diaryEntry = DiaryEntry("day 1", "today sucked because my car exploded")
    assert diaryEntry._title == "day 1"
    assert diaryEntry._contents == "today sucked because my car exploded"

# Test error handling in diary entry initialisation

def test_diary_entry_initialisation_error_handling():
    with pytest.raises(Exception) as e:
        DiaryEntry("", "")
    error_message = str(e.value)
    assert error_message == "Please enter something for both title and contents"

# Test count words function

def test_diary_entry_count_words():
    diaryEntry = DiaryEntry("day 1", "today sucked because my car exploded")
    assert diaryEntry.count_words() == 6