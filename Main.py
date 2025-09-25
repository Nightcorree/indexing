import string
from collections import Counter
from stop_words import get_stop_words


STOP_WORDS = get_stop_words('russian')



def process_text(file_path):
    """
    Читает файл, приводит к нижнему регистру, убирает пунктуацию и стоп-слова.
    Возвращает список уникальных слов.
    """
    with open(file_path, 'r', encoding='utf-8') as f:
        text = f.read()

    text = text.lower()

    translator = str.maketrans('', '', string.punctuation)
    text = text.translate(translator)


    words = [word for word in text.split() if word not in STOP_WORDS]

    return words

def query_similarity(queries, bag_of_words1, bag_of_words2):
    def avg_weight(query_words, bag):
        if not query_words:
            return 0
        weights = [bag[word] for word in query_words if word in bag]
        return sum(weights) / len(query_words) if weights else 0

    for i, query in enumerate(queries, 1):
        query_words = process_query(query)

        score1 = avg_weight(query_words, bag_of_words1)
        score2 = avg_weight(query_words, bag_of_words2)

        print(f"\n--- Запрос {i}: \"{query}\" ---")
        print(f"Слова запроса: {', '.join(query_words)}")
        print(f"Средний вес по text1.txt: {score1:.3f}")
        print(f"Средний вес по text2.txt: {score2:.3f}")

        if score1 > score2:
            print("➡ Ближе к text1.txt")
        elif score2 > score1:
            print("➡ Ближе к text2.txt")
        else:
            print("➡ Равное сходство")

def process_query(query):
    query = query.lower()
    translator = str.maketrans('', '', string.punctuation)
    query = query.translate(translator)
    words = [word for word in query.split() if word not in STOP_WORDS]
    return words



def main():
    file1 = 'text1.txt'
    file2 = 'text2.txt'

    # Обработка файлов
    words1 = process_text(file1)
    words2 = process_text(file2)

    bag_of_words1 = Counter(words1)
    bag_of_words2 = Counter(words2)

    # Получение уникальных слов
    unique_words1 = set(bag_of_words1.keys())
    unique_words2 = set(bag_of_words2.keys())

    def print_analysis(file_name, unique_words, bag_of_words):
        print(f"\n--- Анализ файла: {file_name} ---")
        print(f"Всего уникальных слов: {len(unique_words)}")
        print("Список уникальных слов:", ', '.join(sorted(list(unique_words))))
        print("\nЧастота слов:")
        for word, count in sorted(bag_of_words.items()):
            print(f"  - {word}: {count}")

    print_analysis(file1, unique_words1, bag_of_words1)
    print_analysis(file2, unique_words2, bag_of_words2)

    # Сравнение
    common_words = unique_words1.intersection(unique_words2)
    unique_to_1 = unique_words1.difference(unique_words2)
    unique_to_2 = unique_words2.difference(unique_words1)

    print("\n--- Сравнение текстов ---")
    print(f"Общие слова ({len(common_words)}):", ', '.join(sorted(list(common_words))))
    print(f"Слова, уникальные для '{file1}' ({len(unique_to_1)}):", ', '.join(sorted(list(unique_to_1))))
    print(f"Слова, уникальные для '{file2}' ({len(unique_to_2)}):", ', '.join(sorted(list(unique_to_2))))

    queries = [
        "функциональный и процессный подход к управлению предприятием сравнительный анализ",
        "что такое бизнес-процесс и виды бизнес-процессов примеры",
        "краткое содержание всех частей гарри поттера по порядку с описанием основных событий",
        "сюжет гарри поттера и главные события в борьбе с волан-де-мортом в хогвартсе"
    ]
    query_similarity(queries, bag_of_words1, bag_of_words2)

if __name__ == "__main__":
    main()