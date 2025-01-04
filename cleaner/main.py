from database import Database


class Cleaner:
    def __init__(self):
        self.db = Database()
        # Also lowercase the words in the list
        self.valid_words = [word.lower() for word in open("words.txt", "r").read().splitlines()]
        self.indexes_to_remove = []

    def clean(self):
        indexed_words = self.db.fetch_all_words()
        check_count = 0

        print("Number of indexed words: ", len(indexed_words))
        print("Number of valid words: ", len(self.valid_words))

        for word in indexed_words:
            if word["word"] not in self.valid_words:
                self.indexes_to_remove.append(word)
            
            check_count += 1

            print("\033[H\033[J")
            print(f"Checking words: {check_count}/{len(indexed_words)} ({(check_count/len(indexed_words))*100:.2f}%)")

        print("Number of words to remove: ", len(self.indexes_to_remove))


        self.db.remove_words(self.indexes_to_remove)
            


if __name__ == "__main__":
    cleaner = Cleaner()
    cleaner.clean()
            