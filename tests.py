import pytest
from main import BooksCollector


class TestBooksCollector:

    def test_add_new_book_add_two_books(self):
        collector = BooksCollector()

        collector.add_new_book('Гордость и предубеждение и зомби')
        collector.add_new_book('Что делать, если ваш кот хочет вас убить')

        assert len(collector.get_books_genre()) == 2


    @pytest.mark.parametrize('name', ['', 'А' * 41])
    def test_add_new_book_invalid_name_not_added(self, name):
        collector = BooksCollector()

        collector.add_new_book(name)

        assert name not in collector.get_books_genre()


    @pytest.mark.parametrize('name', ['А', 'А' * 40])
    def test_add_new_book_valid_boundary_name_added(self, name):
        collector = BooksCollector()

        collector.add_new_book(name)

        assert name in collector.get_books_genre()


    def test_add_new_book_duplicate_not_added(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_new_book('Дюна')

        assert len(collector.get_books_genre()) == 1


    def test_get_book_genre_new_book_has_empty_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')

        assert collector.get_book_genre('Дюна') == ''


    def test_set_book_genre_sets_valid_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Шерлок Холмс')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')

        assert collector.get_book_genre('Шерлок Холмс') == 'Детективы'


    def test_get_books_with_specific_genre_returns_books_with_needed_genre(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_new_book('Оно')

        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Оно', 'Ужасы')

        assert collector.get_books_with_specific_genre('Фантастика') == ['Дюна']


    def test_get_books_genre_returns_current_dictionary(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')

        assert collector.get_books_genre() == {'Дюна': ''}


    def test_get_books_for_children_returns_books_without_age_rating(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_new_book('Оно')
        collector.add_new_book('Шерлок Холмс')

        collector.set_book_genre('Дюна', 'Фантастика')
        collector.set_book_genre('Оно', 'Ужасы')
        collector.set_book_genre('Шерлок Холмс', 'Детективы')

        result = collector.get_books_for_children()

        assert 'Дюна' in result
        assert 'Оно' not in result
        assert 'Шерлок Холмс' not in result


    def test_add_book_in_favorites_adds_book(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')

        assert collector.get_list_of_favorites_books() == ['Дюна']


    def test_add_book_in_favorites_not_added_if_book_not_in_collection(self):
        collector = BooksCollector()

        collector.add_book_in_favorites('Дюна')

        assert collector.get_list_of_favorites_books() == []


    def test_delete_book_from_favorites_removes_book(self):
        collector = BooksCollector()

        collector.add_new_book('Дюна')
        collector.add_book_in_favorites('Дюна')
        collector.delete_book_from_favorites('Дюна')

        assert collector.get_list_of_favorites_books() == []