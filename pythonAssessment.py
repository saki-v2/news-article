with open("article.txt", "r") as article:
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

#count for specific words
def count_specific_word(text, word):
    words_in_text = getWords(text)
    search_word = cleanText(word).strip()
    word_count = 0
    for each_word in words_in_text:
        if each_word == search_word:
            word_count += 1
    return word_count

#identify_most_common_word(text)
def identify_most_common_word(text):
    word_in_text = getWords(text)
    if len(word_in_text) == 0:
        return None
    word_counts = {}
    for each_word in word_in_text:
        if each_word in word_counts:
            word_counts[each_word] += 1
        else:
            word_counts[each_word] = 1
    most_common_word = None
    highest_count = 0

    for each_word in word_counts:
        if word_counts[each_word] > highest_count:
            highest_count = word_counts[each_word]
            most_common_word = each_word
    return most_common_word


#average word length calculation
def calculate_average_word_length(text):
    words_in_text = getWords(text)
    if len(words_in_text) == 0:
        return 0
    total_letters = 0
    for each_word in words_in_text:
        total_letters += len(each_word)
    average_length = total_letters / len(words_in_text)
    return average_length


#Count no. of paragraphs
def count_paragraphs(text):
    lines_in_text = text.split("\n")
    paragraph_count = 0
    inside_paragraph = False
    for each_line in lines_in_text:
        if each_line.strip() == "":
            inside_paragraph = False
        elif inside_paragraph == False:
            paragraph_count += 1
            inside_paragraph = True
    if paragraph_count == 0:
        return 1
    return paragraph_count

#count the no. of sentences
def count_sentences(text):
    text = text.replace("Inc.", "Inc")
    text = text.replace("Dr.", "Dr")
    sentence_count = 0
    previous_character = ""
    for character in text:
        if character in ".!?" and previous_character not in ".!?":
            sentence_count += 1
        previous_character = character
    if sentence_count == 0:
        return 1
    return sentence_count


#get the number of words in the article and also display the first ten words
all_words = getWords(article_text)
print("Total words found:", len(all_words))
print("First 10 words:", all_words[:10])

#prints the number of times a word appears
word_to_find = "pie"
word_total = count_specific_word(article_text, word_to_find)
print(f"{word_to_find} appears in the document {word_total} times")

#prints the word that is most common
most_common = identify_most_common_word(article_text)
print(f"The most common word is: {most_common}")

#prints the average word length calculated
average_word_length = calculate_average_word_length(article_text)
print(f"The average word length is: {average_word_length:.2f}")

#prints the number of paragraphs in the article
paragraph_total = count_paragraphs(article_text)
print(f"This document has {paragraph_total} paragraphs")

#prints the number of sentences
sentence_total = count_sentences(article_text)
print(f"The document has {sentence_total} sentences")

#counts the words in the article that are longer than ten letters
long_word_total = 0
word_position = 0
while word_position < len(all_words):
    if len(all_words[word_position]) > 10:
        long_word_total += 1
    word_position += 1
print(f"The article has {long_word_total} words longer than ten letters")