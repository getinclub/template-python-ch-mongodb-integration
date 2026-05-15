import mongomock
from src.books import insert_books, list_books

def test_books():
    client = mongomock.MongoClient()
    col = client.db.books
    insert_books(col, [{'title': 'Dune', 'author': 'Herbert', 'year': 1965}])
    assert len(list_books(col)) == 1
