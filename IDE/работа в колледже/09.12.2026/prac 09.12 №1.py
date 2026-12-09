text = input()
unique_words = set(text.split())
print(f"Количество: {len(unique_words)}")
print("Слова: ", *sorted(unique_words))