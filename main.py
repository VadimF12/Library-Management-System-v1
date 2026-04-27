import storage
import services
import analytics


def main():
    # 1. Загрузка данных при старте (Пункт 8 ТЗ)
    books = storage.load_data("books.json", "book")
    readers = storage.load_data("readers.json", "reader")
    loans = storage.load_data("loans.json", "loan")

    while True:
        print("\n--- СИСТЕМА УПРАВЛЕНИЯ БИБЛИОТЕКОЙ ---")
        print("1. Книги: Добавить / Просмотреть / Поиск / Редактировать")
        print("2. Читатели: Регистрация / Список / Книги на руках")
        print("3. Выдачи: Выдать книгу / Вернуть / Активные выдачи")
        print("4. Аналитика: Популярное / Просрочки / Топ читателей / Итого")
        print("0. Сохранить и выйти")

        choice = input("\nВыберите действие: ")

        try:
            # --- РАБОТА С КНИГАМИ ---
            if choice == "1":
                sub = input("а) Добавить, б) Каталог, в) Поиск, г) Редактировать: ").lower()
                if sub == "а":
                    t = input("Название: ").strip()
                    a = input("Автор: ").strip()
                    y = int(input("Год: "))
                    count = int(input("Кол-во: "))

                    result = services.add_book(books, t, a, y, count)
                    print(result)
                elif sub == "б":
                    for b in services.view_books(books):
                        print(f"ID: {b.id} | {b.title} ({b.author}) - {b.available}/{b.total}")
                elif sub == "в":
                    q = input("Введите название или автора: ")
                    for b in services.search_books(books, q):
                        print(f"Найдено: {b.title} (ID: {b.id})")
                elif sub == "г":
                    bid = int(input("ID книги для правки: "))
                    nt = input("Новое название (Enter чтобы пропустить): ")
                    print(services.edit_book(books, bid, title=nt if nt else None))

            # --- РАБОТА С ЧИТАТЕЛЯМИ ---
            elif choice == "2":
                sub = input("а) Регистрация, б) Список, в) Книги на руках: ").lower()
                if sub == "а":
                    n = input("Имя: ");
                    p = input("Телефон: ");
                    e = input("Email: ")
                    print(services.add_reader(readers, n, p, e))
                elif sub == "б":
                    for r in services.view_readers(readers):
                        print(f"ID: {r.id} | {r.name} | {r.phone}")
                elif sub == "в":
                    rid = int(input("ID читателя: "))
                    for l in services.get_reader_loans(loans, rid):
                        print(f"Книга ID: {l.book} | Должен вернуть: {l.d_due}")

            # --- РАБОТА С ВЫДАЧАМИ ---
            elif choice == "3":
                sub = input("а) Выдать, б) Вернуть, в) Активные: ").lower()
                if sub == "а":
                    bid = int(input("ID книги: "));
                    rid = int(input("ID читателя: "))
                    print(services.issue_book(books, readers, loans, bid, rid))
                elif sub == "б":
                    lid = int(input("ID выдачи: "))
                    print(services.return_book(loans, books, lid))
                elif sub == "в":
                    for l in services.view_active_loans(loans):
                        print(f"Выдача №{l.id} | Читатель: {l.reader} | Книга: {l.book}")

            # --- АНАЛИТИКА ---
            elif choice == "4":
                sub = input("а) Популярная книга, б) Просрочки, в) Топ читателей, г) Итого книг: ").lower()
                if sub == "а":
                    print(analytics.get_popular_book(loans, books))
                elif sub == "б":
                    for l in analytics.get_overdue_loans(loans):
                        print(f"ПРОСРОЧЕНО! Выдача №{l.id} (вернуть до {l.d_due})")
                elif sub == "в":
                    print(analytics.get_top_readers(loans, readers))
                elif sub == "г":
                    print(f"Всего экземпляров в фонде: {analytics.get_total_books(books)}")

            # --- ВЫХОД ---
            elif choice == "0":
                storage.save_data("books.json", books)
                storage.save_data("readers.json", readers)
                storage.save_data("loans.json", loans)
                print("Данные сохранены. До свидания!")
                break

        except (ValueError, LookupError, RuntimeError) as e:
            print(f"\n[ОШИБКА] {e}")
        except Exception as e:
            print(f"\n[КРИТИЧЕСКАЯ ОШИБКА] {e}")


if __name__ == "__main__":
    main()