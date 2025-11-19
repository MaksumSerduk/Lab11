import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.tokenize import word_tokenize
from collections import Counter
import matplotlib.pyplot as plt
import string

nltk.download('gutenberg')
nltk.download('punkt')
nltk.download('stopwords')

text = gutenberg.raw('melville-moby_dick.txt')

#Підрахунок кількості слів
words = word_tokenize(text)
num_words = len(words)
print(f"Кількість слів у тексті: {num_words}")

words_lower = [w.lower() for w in words if w.isalpha()]

#10 найбільш вживаних слів (оригінальний текст)
counter = Counter(words_lower)
most_common_words = counter.most_common(10)
print("10 найбільш вживаних слів (оригінал):", most_common_words)

#Стовпчастої діаграми
plt.figure(figsize=(10,5))
plt.bar([w[0] for w in most_common_words], [w[1] for w in most_common_words], color='skyblue')
plt.title("10 найбільш вживаних слів у тексті (оригінал)")
plt.ylabel("Кількість вживань")
plt.show()

#Видалення стоп-слів
stop_words = set(stopwords.words('english'))
filtered_words = [w for w in words_lower if w not in stop_words]

#10 найбільш вживаних слів після очищення
counter_filtered = Counter(filtered_words)
most_common_filtered = counter_filtered.most_common(10)
print("10 найбільш вживаних слів після видалення стоп-слів:", most_common_filtered)

#Побудова стовпчастої діаграми після очищення
plt.figure(figsize=(10,5))
plt.bar([w[0] for w in most_common_filtered], [w[1] for w in most_common_filtered], color='orange')
plt.title("10 найбільш вживаних слів після видалення стоп-слів")
plt.ylabel("Кількість вживань")
plt.show()
