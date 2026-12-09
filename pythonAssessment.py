with open("article.txt", "r", encoding="utf-8") as article:
    article_text = article.read()


#removal of all symbols from the document
def cleanText(text):
    text = text.lower()
    text = text.replace("-", " ")
    text = text.replace("–", " ")
    text = text.replace("—", " ")
    punctuation_marks = ".,!?;:\"'“”‘’()[]{}#*"
    cleaned_text = ""
    for character in text:
        if character not in punctuation_marks:
            cleaned_text = cleaned_text + character
    return cleaned_text

#splitting text so we have multiple strings
def getWords(text):
    cleaned_text = cleanText(text)
    word_list = cleaned_text.split()
    return word_list

#shows the total number of words and the fist 10 words
all_words = getWords(article_text)
print("Total words found:", len(all_words))
print("First 10 words:", all_words[:10])

#count for specific words
def count_specific_word(text, word):
    words_in_text = getWords(text)
    search_word = cleanText(word).strip()
    word_count = 0
    for each_word in words_in_text:
        if each_word == search_word:
            word_count += 1
    return word_count
word_to_find = input("get the word count: ")
word_total = count_specific_word(article_text, word_to_find)
print(f"{word_to_find} appear in the document {word_total} times")