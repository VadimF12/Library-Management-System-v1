from datetime import datetime, timedelta
from models import Book, Reader, Loan


def add_book(book_list, title, author, year, total):
    if total <= 0:
        raise ValueError("Количество книг должно быть положительным.")

    title_clean = title.strip().lower()
    author_clean = author.strip().lower()

    for b in book_list:
        if b.title.strip().lower() == title_clean and \
                b.author.strip().lower() == author_clean and \
                b.year == year:
            b.available += total
            b.total += total
            return f"Книга уже была в каталоге. Количество увеличено на {total}."

    # Если не нашли — создаем новую
    new_id = book_list[-1].id + 1 if book_list else 1
    new_book = Book(new_id, title, author, year, total, total)
    book_list.append(new_book)
    return f"Новая книга '{title}' добавлена (ID: {new_id})."

def view_books(book_list):
    if not book_list:
        raise LookupError("Каталог книг пуст.")
    return book_list

def search_books(book_list, query):
    query = query.lower()
    results = [b for b in book_list if query in b.title.lower() or query in b.author.lower()]
    if not results:
        raise LookupError(f"По запросу '{query}' ничего не найдено.")
    return results

def edit_book(book_list, book_id, title=None, author=None, year=None):
    book = next((b for b in book_list if b.id == book_id), None)
    if not book:
        raise LookupError(f"Книга с ID {book_id} не найдена.")
    if title: book.title = title
    if author: book.author = author
    if year: book.year = year
    return f"Данные книги (ID: {book_id}) обновлены."

def add_reader(readers_list, name, phone, email):
    if "@" not in email:
        raise ValueError("Некорректный email.")
    if any(r.phone == phone for r in readers_list):
        raise ValueError(f"Читатель с номером {phone} уже существует.")
    new_id = readers_list[-1].id + 1 if readers_list else 1
    new_reader = Reader(new_id, name, phone, email)
    readers_list.append(new_reader)
    return f"Читатель {name} зарегистрирован (ID: {new_id})."

def view_readers(readers_list):
    if not readers_list:
        raise LookupError("Список читателей пуст.")
    return readers_list

def get_reader_loans(loan_list, reader_id):
    reader_books = [l for l in loan_list if l.reader == reader_id and l.d_return is None]
    if not reader_books:
        raise LookupError(f"У читателя с ID {reader_id} сейчас нет книг на руках.")
    return reader_books

def issue_book(book_list, readers_list, loan_list, book_id, reader_id):
    book = next((b for b in book_list if b.id == book_id), None)
    if not book: raise LookupError(f"Книга ID {book_id} не найдена.")
    if book.available <= 0: raise RuntimeError(f"'{book.title}' нет в наличии.")
    reader = next((r for r in readers_list if r.id == reader_id), None)
    if not reader: raise LookupError(f"Читатель ID {reader_id} не найден.")

    new_id = loan_list[-1].id + 1 if loan_list else 1
    d_issue = datetime.now().strftime("%Y-%m-%d")
    d_due = (datetime.now() + timedelta(days=14)).strftime("%Y-%m-%d")
    new_loan = Loan(new_id, reader_id, book_id, d_issue, d_due)
    loan_list.append(new_loan)
    book.available -= 1
    return f"Книга выдана до {d_due}."

def return_book(loan_list, book_list, loan_id):
    loan = next((l for l in loan_list if l.id == loan_id), None)
    if not loan: raise LookupError(f"Запись о выдаче ID {loan_id} не найдена.")
    if loan.d_return: raise RuntimeError("Эта книга уже возвращена.")
    book = next((b for b in book_list if b.id == loan.book), None)
    if book: book.available += 1
    loan.d_return = datetime.now().strftime("%Y-%m-%d")
    return "Возврат оформлен успешно."

def view_active_loans(loan_list):
    active = [l for l in loan_list if l.d_return is None]
    if not active:
        raise LookupError("Активных выдач нет.")
    return active