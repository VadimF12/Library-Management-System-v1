from datetime import datetime

def get_popular_book(loan_list, book_list):
    if not loan_list:
        raise LookupError("История выдач пуста.")
    stats = {}
    for l in loan_list:
        stats[l.book] = stats.get(l.book, 0) + 1
    popular_id = max(stats, key=stats.get)
    count = stats[popular_id]
    book = next((b for b in book_list if b.id == popular_id), None)
    if not book:
        raise LookupError(f"Книга с ID {popular_id} удалена.")
    return f"Самая популярная книга: '{book.title}' (брали {count} раз)"

def get_total_books(book_list):
    return sum(book.total for book in book_list) if book_list else 0

def get_overdue_loans(loan_list):
    today = datetime.now().strftime("%Y-%m-%d")
    overdue = [l for l in loan_list if l.d_return is None and l.d_due < today]
    if not overdue:
        raise LookupError("Просроченных книг нет.")
    return overdue

def get_top_readers(loan_list, readers_list):
    if not loan_list:
        raise LookupError("История выдач пуста.")
    stats = {}
    for l in loan_list:
        stats[l.reader] = stats.get(l.reader, 0) + 1
    top_id = max(stats, key=stats.get)
    count = stats[top_id]
    reader = next((r for r in readers_list if r.id == top_id), None)
    if not reader:
        raise LookupError(f"Читатель ID {top_id} не найден.")
    return f"Топ читатель: {reader.name} (выдач: {count})"