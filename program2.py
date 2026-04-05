import urllib.parse
import pyperclip

def main():
    # 3.1 Отримуємо закодоване посилання
    encoded_url = "https://uk.wikipedia.org/wiki/%D0%A8%D1%82%D1%83%D1%87%D0%BD%D0%B8%D0%B9_%D1%96%D0%BD%D1%82%D0%B5%D0%BB%D0%B5%D0%BA%D1%82"
    
    # Перетворюємо його до читабельного формату (UTF-8)
    decoded_url = urllib.parse.unquote(encoded_url)
    
    print("Закодоване посилання (Punycode / URL Encode):")
    print(encoded_url)
    print("\nРозкодоване посилання (Нормальне):")
    print(decoded_url)
    
    # Копіюємо в буфер обміну ОС
    try:
        pyperclip.copy(decoded_url)
        print("\n[Успішно] Розкодоване посилання автоматично скопійовано в буфер обміну!")
        print("Спробуйте натиснути Ctrl+V у будь-якому текстовому редакторі.")
    except Exception as e:
        print(f"\n[Помилка] Не вдалося скопіювати в буфер обміну: {e}")

if __name__ == "__main__":
    main()