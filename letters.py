
words = ["hello", "cat", "python", "dog", "programming", "sun", "computer"]

# counter
count = 0

#for loop to go through each word
for word in words:
    # Count words that have 5 or more letters
    if len(word) >= 5:
        count += 1

# result
print(f"Number of words with 5 or more letters: {count}")