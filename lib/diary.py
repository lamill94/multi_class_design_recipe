class Diary:

    def __init__(self):
        self._entries = []

    def add(self, entry):
        if entry == "":
            raise Exception("Please enter a valid entry")
        else:
            self._entries.append(entry)

    def all(self):
        if self._entries == []:
            raise Exception("No diary entries yet!")
        else:
            return self._entries
    
    def find_best_entry_for_reading_time(self, wpm, minutes):

        if not wpm or not minutes:
            raise Exception("Please enter words per minute and minutes")
        elif not self._entries:
            raise Exception("No diary entries yet!")
        else:
            num_of_words = wpm * minutes
            valid_entries = [entry for entry in self._entries if entry.count_words() <= num_of_words]
            return max(valid_entries, key = lambda entry: entry.count_words(), default = None)