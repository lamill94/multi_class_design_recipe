# {{PROBLEM}} Multi-Class Planned Design Recipe

## 1. Describe the Problem

_Put or write the user story here. Add any clarifying notes you might have._

As a user
So that I can record my experiences
I want to keep a regular diary

As a user
So that I can reflect on my experiences
I want to read my past diary entries

As a user
So that I can reflect on my experiences in my busy day
I want to select diary entries to read based on how much time I have and my reading speed

As a user
So that I can keep track of my tasks
I want to keep a todo list along with my diary

As a user
So that I can keep track of my contacts
I want to see a list of all of the mobile phone numbers in all my diary entries

## 2. Design the Class System

_Consider diagramming out the classes and their relationships. Take care to
focus on the details you see as important, not everything. The diagram below
uses asciiflow.com but you could also use excalidraw.com, draw.io, or miro.com_

┌─────────────────────────────────────────────────┐
│ Diary:                                          │
│ - entries                                       │
│ - add(DiaryEntry)                               │
│ - all                                           │
│ - find_best_entry_for_reading_time(wpm, minutes)│
└───────────┬─────────────────────────────────────┘
            │
            │ owns a list of
            ▼
┌──────────────────────────────┐
│ DiaryEntry (title, contents):│
│ - count_words                │
│                              │
│                              │
│                              │
└───────────┬──────────────────┘
            │
            │ owns a list of
            ▼
┌──────────────────────────────┐
│ PhoneNumber:                 │
│ -                            │
│                              │
│                              │
│                              │
└──────────────────────────────┘

_Also design the interface of each class in more detail._

```python

class Diary:

    def __init__(self):
        # Side effects: creates empty list (entries)

    def add(self, entry):
        # Params: entry - an instance of a DiaryEntry
        # Side effects: adds an instance of a DiaryEntry to the entries list

    def all(self):
        # Side effects: shows all diary entries

    def find_best_entry_for_reading_time(self, wpm, minutes):
        # Params:
            # wpm (words per minute) - an int
            # minutes (that user has) - an int
        # Returns:
            # an instance of DiaryEntry representing the entry that is closest to, 
            # but not over, the length that the user could read in the minutes they 
            # have available given their reading speed.
    
class DiaryEntry:

    def __init(self, title, contents):
        # Params:
            # title - a string
            # contents a string

    def count_words(self):
        # Returns how many words are in the contents

class PhoneNumber:
    # Child of Diary Entry

class TaskList:

class Task:
    # Child of TaskList

```

## 3. Create Examples as Integration Tests

_Create examples of the classes being used together in different situations and
combinations that reflect the ways in which the system will be used._

```python

# Test that diary can add and list several diary entries

    diary = Diary()
    diaryEntry1 = DiaryEntry("day 1", "today sucked because my car exploded")
    diaryEntry2 = DiaryEntry("day 2", "today was great because someone bought me a new car")
    diary.add(diaryEntry1)
    diary.add(diaryEntry2)
    assert diary.all() == [diaryEntry1, diaryEntry2]

```

## 4. Create Examples as Unit Tests

_Create examples, where appropriate, of the behaviour of each relevant class at
a more granular level of detail._

```python

# Test that diary entry is initialised

    diaryEntry = DiaryEntry("day 1", "today sucked because my car exploded")
    assert diaryEntry._title == "day 1"
    assert diaryEntry._contents == "today sucked because my car exploded"

# Test that diary is initialised

    diary = Diary()
    assert diary._entries == []

```

_Encode each example as a test. You can add to the above list as you go._

## 5. Implement the Behaviour

_After each test you write, follow the test-driving process of red, green,
refactor to implement the behaviour._
