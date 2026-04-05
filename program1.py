import re

# 2.2. Функція для правильного сортування (Українська -> Англійська)
def custom_sort_key(word):
    # Задаємо правильний порядок літер
    ukr_abc = "абвгґдеєжзиіїйклмнопрстуфхцчшщьюя"
    eng_abc = "abcdefghijklmnopqrstuvwxyz"
    
    # Створюємо словник ваг: чим менша цифра, тим вище літера у списку
    rank = {}
    for i, char in enumerate(ukr_abc):
        rank[char] = i
    for i, char in enumerate(eng_abc):
        rank[char] = len(ukr_abc) + i
        
    # Повертаємо список ваг для кожної літери у слові
    return [rank.get(char.lower(), 1000) for char in word]

def main():
    # 2.3 Читання файлу
    try:
        with open('text.txt', 'r', encoding='utf-8') as f:
            text = f.read()
    except FileNotFoundError:
        print("Файл text.txt не знайдено!")
        return

    print("--- ОРИГІНАЛЬНИЙ ТЕКСТ ---")
    print(text)
    print("-" * 50)

    # Витягуємо всі слова з тексту (ігноруючи крапки, коми тощо)
    words = re.findall(r'[А-Яа-яЄєІіЇїҐґA-Za-z_]+', text)
    
    # Видаляємо дублікати для красивого списку (залишаємо унікальні слова)
    unique_words = list(set(words))
    
    # Сортуємо слова, використовуючи нашу кастомну функцію
    sorted_words = sorted(unique_words, key=custom_sort_key)

    print("--- ВІДСОРТОВАНИЙ СПИСОК СЛІВ ---")
    print(sorted_words)

if __name__ == "__main__":
    main()