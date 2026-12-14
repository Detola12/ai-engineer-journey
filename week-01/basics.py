
# Exercise 1: This function counts the number of words in a given text.
def count_words(text):
    words = text.split()
    return (f"Number of words: {len(words)}")

# Exercise 2: This function calculates the frequency of each word in a given text.
def word_frequency(text):
    frequency = {}
    for word in text.split():
        word = word.lower().strip(".,!?;")
        frequency[word] = frequency.get(word, 0) + 1
    return frequency
        

def filter_evens(numbers):
    evens = [num for num in numbers if num % 2 == 0]
    return (f"Even numbers: {evens}")

def square_all(numbers):
    squares = [num ** 2 for num in numbers]
    return (f"Squares: {squares}")

def merge_dicts(a, b):
    merged = {**a, **b}
    return (f"Merged Dictionary: {merged}")

def unique_items(items):
    unique = set(items)
    return (f"Unique items: {unique}")

def longest_word(text):
    words = text.split()
    if words == "":
        return ("No words found.")
    longest = max(words, key=len)
    return (f"Longest word: {longest}")

def greet(name, greeting="Hello"):
    return (f"{greeting}, {name}!")

def total(*numbers):
    total_sum = sum(numbers)
    return (f"Total sum: {total_sum}")

def describe(**info):
    for key, value in info.items():
        return (f"{key}: {value}")

if __name__ == "__main__":
    print(count_words("the quick brown fox"))
    print(f"Word frequency: {word_frequency('the quick brown fox the')}")
    print(filter_evens([1, 2, 3, 4, 5, 6]))
    print(square_all([1, 2, 3, 4, 5]))
    print(merge_dicts({'a': 1, 'b': 2}, {'b': 3, 'c': 4}))
    print(unique_items([1, 2, 2, 3, 4, 4, 5]))
    print(longest_word("the quick brown fox jumps over the lazy dog"))
    print(greet("Alice"))
    print(total(1, 2, 3))
    describe(name="Emmanuel", city="Oshawa")