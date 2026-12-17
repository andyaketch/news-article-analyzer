# pythonAssessment.py
import re


def count_specific_word(text, word):
    # count how many times the word apears
    if text == "" or word == "":
        return 0
    words = re.findall(r"[a-zA-Z']+", text.lower())
    count = 0
    for w in words:
        if w == word.lower():
            count += 1
    return count


def identify_most_common_word(text):
    if text.strip() == "":
        return None
    words = re.findall(r"[a-zA-Z']+", text.lower())
    if len(words) == 0:
        return None
    counts = {}
    for w in words:
        if w in counts:
            counts[w] += 1
        else:
            counts[w] = 1
    most_common = None
    highest = 0
    for w in counts:
        if counts[w] > highest:
            highest = counts[w]
            most_common = w
    return most_common


def calculate_average_word_length(text):
    # punctuaton is left out here
    words = re.findall(r"[a-zA-Z0-9]+", text)
    if len(words) == 0:
        return 0
    total = 0
    for w in words:
        total += len(w)
    return total / len(words)


def count_paragraphs(text):
    if text.strip() == "":
        return 1
    # paragraphs are seperated by empty lines
    blocks = re.split(r"\n\s*\n", text.strip())
    count = 0
    for b in blocks:
        if b.strip() != "":
            count += 1
    return count


def count_sentences(text):
    if text.strip() == "":
        return 1
    sentences = re.split(r"[.!?]+", text)
    count = 0
    for s in sentences:
        if s.strip() != "":
            count += 1
    if count == 0:
        return 1
    return count


def main():
    # read the artical file
    try:
        with open("news_article.txt", "r", encoding="utf-8") as file:
            article = file.read()
    except FileNotFoundError:
        print("File not found. Make sure news_article.txt is in the same folder.")
        return

    again = "yes"
    while again == "yes":
        word = input("Enter a word to search for: ")
        count = count_specific_word(article, word)
        if count == 0:
            print(f"The word '{word}' was not found.")
        else:
            print(f"The word '{word}' appears {count} time(s).")
        again = input("Search another word? (yes/no): ").strip().lower()

    print("Most common word:", identify_most_common_word(article))
    print("Average word length:", round(calculate_average_word_length(article), 2))
    print("Number of paragraphs:", count_paragraphs(article))
    print("Number of sentences:", count_sentences(article))


if __name__ == "__main__":
    main()