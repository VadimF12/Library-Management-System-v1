import unittest
from models import Book, Reader, Loan
import services
import analytics
from datetime import datetime, timedelta


class TestLibrarySystem(unittest.TestCase):

    def setUp(self):
        """Подготовка данных перед каждым тестом"""
        self.books = [
            Book(1, "Тестовая книга", "Автор Тест", 2024, 5, 5)
        ]
        self.readers = [
            Reader(1, "Иван Иванов", "123456", "ivan@test.com")
        ]
        self.loans = []

    def test_1_issue_book(self):
        """Проверка выдачи книги (Пункт 11 ТЗ)"""
        # Выдаем книгу
        result = services.issue_book(self.books, self.readers, self.loans, 1, 1)

        self.assertEqual(len(self.loans), 1)
        self.assertEqual(self.loans[0].book, 1)
        self.assertEqual(self.loans[0].reader, 1)
        self.assertIn("выдана", result)

    def test_2_decrease_available_copies(self):
        """Проверка уменьшения доступных экземпляров (Пункт 11 ТЗ)"""
        initial_available = self.books[0].available  # Было 5
        services.issue_book(self.books, self.readers, self.loans, 1, 1)

        # Стало 4
        self.assertEqual(self.books[0].available, initial_available - 1)

    def test_3_return_book(self):
        """Проверка возврата книги (Пункт 11 ТЗ)"""
        # Сначала выдаем
        services.issue_book(self.books, self.readers, self.loans, 1, 1)
        loan_id = self.loans[0].id

        # Теперь возвращаем
        services.return_book(self.loans, self.books, loan_id)

        self.assertEqual(self.books[0].available, 5)
        self.assertIsNotNone(self.loans[0].d_return)

    def test_4_overdue_logic(self):
        """Проверка определения просроченной книги (Пункт 11 ТЗ)"""
        # Создаем "искусственную" просроченную выдачу (срок возврата был 5 дней назад)
        past_date = (datetime.now() - timedelta(days=20)).strftime("%Y-%m-%d")
        due_date = (datetime.now() - timedelta(days=5)).strftime("%Y-%m-%d")

        overdue_loan = Loan(100, 1, 1, past_date, due_date)
        self.loans.append(overdue_loan)

        # Проверяем, видит ли её аналитика
        overdue_list = analytics.get_overdue_loans(self.loans)
        self.assertEqual(len(overdue_list), 1)
        self.assertEqual(overdue_list[0].id, 100)


if __name__ == "__main__":
    unittest.main()