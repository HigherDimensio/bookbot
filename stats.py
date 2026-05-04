#BootDev Bookbot stats

def get_no_words(sample):
        return len(sample.split())

def get_letters(sample):
	count = {}
	for i in range (0,len(sample)):
		letter = sample[i:(i+1)].lower()
		if letter in count:
			count[letter] += 1
		else:
			count[letter] = 1
	return sorted(count.items(), key=lambda item: item[1], reverse=True)
