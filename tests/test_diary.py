from lib.diary import *
import pytest

# Test that diary is initialised

def test_diary_initialisation():
    diary = Diary()
    assert diary._entries == []

# Test diary add function error handling

def test_diary_add_function_error_handling():
    diary = Diary()
    with pytest.raises(Exception) as e:
        diary.add("")
    error_handling = str(e.value)
    assert error_handling == "Please enter a valid entry"

# Test diary all function error handling

def test_diary_all_function_error_handling():
    diary = Diary()
    with pytest.raises(Exception) as e:
        diary.all()
    error_handling = str(e.value)
    assert error_handling == "No diary entries yet!"

# Test diary find_best_entry_for_reading_time function error handling (no entries)

def test_diary_find_best_entry_for_reading_time_function_error_handling_no_entries():
    diary = Diary()
    with pytest.raises(Exception) as e:
        diary.find_best_entry_for_reading_time(3, 1)
    error_handling = str(e.value)
    assert error_handling == "No diary entries yet!"

# Test diary find_best_entry_for_reading_time function error handling (no wpm or minutes)

def test_diary_find_best_entry_for_reading_time_function_error_handling_no_wpm():
    diary = Diary()
    with pytest.raises(Exception) as e:
        diary.find_best_entry_for_reading_time(None, None)
    error_handling = str(e.value)
    assert error_handling == "Please enter words per minute and minutes"