from lib.diary import *
from lib.diary_entry import *

# Test that diary can add and list a diary entry

def test_diary_integration_add_and_all_diary_entry():
    diary = Diary()
    diaryEntry = DiaryEntry("day 1", "today sucked because my car exploded")
    diary.add(diaryEntry)
    assert diary.all() == [diaryEntry]

# Test that diary can add and list several diary entries

def test_diary_integration_add_and_all_diary_entries():
    diary = Diary()
    diaryEntry1 = DiaryEntry("day 1", "today sucked because my car exploded")
    diaryEntry2 = DiaryEntry("day 2", "today was great because someone bought me a new car")
    diary.add(diaryEntry1)
    diary.add(diaryEntry2)
    assert diary.all() == [diaryEntry1, diaryEntry2]

# Test that diary can return best entry for reading time for several diary entries

def test_diary_integration_find_best_entry_for_reading_time_diary_entries():
    diary = Diary()
    diaryEntry1 = DiaryEntry("day 1", "today sucked because my car exploded")
    diaryEntry2 = DiaryEntry("day 2", "today was lovely")
    diaryEntry3 = DiaryEntry("day 3", "go liverpool")
    diary.add(diaryEntry1)
    diary.add(diaryEntry2)
    diary.add(diaryEntry3)
    assert diary.find_best_entry_for_reading_time(3, 1) == diaryEntry2