import mpmath as mp

# PROJECT PI
# Hidden Language Experiment

DIGITS = 100000

print("PROJECT PI STARTING")

# Calculate PI
mp.mp.dps = DIGITS + 10
pi_digits = str(mp.pi).split(".")[1][:DIGITS]

print("Digits collected:", len(pi_digits))


# Convert words into numbers
def encode(word):
    result = ""

    for letter in word.upper():
        if letter == " ":
            result += "00"
        elif "A" <= letter <= "Z":
            result += f"{ord(letter) - 64:02d}"

    return result


# Search for a word
def search_word(word):
    code = encode(word)
    position = pi_digits.find(code)

    if position == -1:
        print(word, "NOT FOUND")
    else:
        print(word, "FOUND!")
        print("Position:", position + 1)


# Test words
words = [
    "HELLO",
    "WORLD",
    "LOVE",
    "SCIENCE",
    "UNIVERSE",
    "MATHEMATICS",
    "KNOWLEDGE"
]

print("\nSEARCH RESULTS")

for word in words:
    search_word(word)

print("\nINVESTIGATION COMPLETE")
