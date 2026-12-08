import re
from collections import Counter


def count_specific_word(text, search_word):
    words = re.findall(r'\b\w+\b', text.lower())
    search_word = search_word.lower()

    count = 0

    for word in words:
        if word == search_word:
            count += 1

    return count


def identify_most_common_word(text):
    words = re.findall(r'\b[a-zA-Z]+\b', text.lower())

    if not words:
        return None

    word_counts = Counter(words)

    most_common_word = word_counts.most_common(1)[0][0]

    return most_common_word


def calculate_average_word_length(text):
    words = re.findall(r'\b[a-zA-Z]+\b', text)

    if not words:
        return 0

    total_length = 0

    for word in words:
        total_length += len(word)

    average_length = total_length / len(words)

    return float(average_length)


def count_paragraphs(text):
    if not text.strip():
        return 1

    paragraphs = re.split(r'\n\s*\n', text.strip())

    return len(paragraphs)


def count_sentences(text):
    if not text.strip():
        return 1

    sentences = re.findall(r'[.!?]+', text)

    return len(sentences)


def main():
    print("\n===== NEWS ARTICLE ANALYSIS =====")

    try:
        with open("news_article.txt", "r", encoding="utf-8") as file:
            article_text = file.read()
    except FileNotFoundError:
        print("Error: news_article.txt was not found.")
        print("Place the article in 'news_article.txt' in this directory, then run the program again.")
        return

    print("Most common word:",
          identify_most_common_word(article_text))

    print("Average word length:",
          calculate_average_word_length(article_text))

    print("Number of paragraphs:",
          count_paragraphs(article_text))

    print("Number of sentences:",
          count_sentences(article_text))

    while True:
        search_word = input("Enter a word to search for: ")

        if search_word:
            count = count_specific_word(article_text, search_word)
            print("Word count:", count)
        else:
            print("Please enter a valid word.")

        choice = input("Would you like to search again? (yes/no): ").lower()

        if choice != "yes":
            print("Thank you for using the News Article Analyzer!")
            break


if __name__ == "__main__":
    main()