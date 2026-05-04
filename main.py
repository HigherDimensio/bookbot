#BootDev BookBot

from stats import get_no_words, get_letters
import sys

def main():
	if len(sys.argv) !=2:
		print("Usage: python3 main.py <path_to_book>")
		sys.exit(1)
	text = get_book_text(sys.argv[1])
	no_words = get_no_words(text)
	letters = get_letters(text)
	print(f"""============ BOOKBOT ============
Analyzing book found at {sys.argv[1]}...
----------- Word Count ----------
Found {no_words} total words
--------- Character Count -------""")
	for i in range(0,len(letters)):
		if letters[i][0].isalpha():
			print(f"{letters[i][0]}: {letters[i][1]}")
	print("============= END ===============")
def get_book_text(filepath):
        with open(filepath) as file:
                return file.read()

main()
