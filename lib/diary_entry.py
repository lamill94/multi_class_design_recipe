class DiaryEntry:

    def __init__(self, title, contents):
        if title == "" or contents == "":
            raise Exception("Please enter something for both title and contents")
        else:
            self._title = title
            self._contents = contents
            self._start_index = 0

    def count_words(self):
        return len(self._contents.split())