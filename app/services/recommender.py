import re
from app.models.schemas import Book, PredictResponse

STOP_WORDS = {'a', 'an', 'and', 'are', 'book', 'books', 'for', 'i', 'in', 'is', 'me', 'of', 'on', 'the', 'to', 'want', 'you'}


def reply_to_customer(prompt: str, books: list[Book]) -> PredictResponse:
    text = prompt.lower().strip()
    if any(word in text for word in ('shipping', 'delivery', 'arrive')):
        return PredictResponse(reply='This practice store does not ship orders. Checkout saves a demo order only.')
    if any(word in text for word in ('return', 'refund')):
        return PredictResponse(reply='This is a demo bookstore, so payments and returns are not enabled.')
    if any(word in text for word in ('order status', 'my order', 'track')):
        return PredictResponse(reply='Demo orders are saved in the bookstore database. The confirmation shows your order number.')

    words = set(re.findall(r'[a-z0-9]+', text)) - STOP_WORDS
    scored = []
    for book in books:
        title_words = set(re.findall(r'[a-z0-9]+', book.title.lower()))
        genre_words = set(re.findall(r'[a-z0-9]+', book.genre.lower()))
        other_words = set(re.findall(r'[a-z0-9]+', f'{book.author} {book.description}'.lower()))
        score = 3 * len(words & title_words) + 2 * len(words & genre_words) + len(words & other_words)
        if score:
            scored.append((score, book))
    scored.sort(key=lambda item: (-item[0], item[1].title))
    if scored:
        matches = [book for _, book in scored[:3]]
        titles = ', '.join(book.title for book in matches)
        return PredictResponse(reply=f'You might like {titles}. Select a book to add it to your cart.', recommendedBookIds=[book.id for book in matches])
    if not books:
        return PredictResponse(reply='Our catalog is temporarily unavailable. Please try again shortly.')
    return PredictResponse(reply='Tell me a genre, author, or topic you enjoy, and I will suggest a book from our catalog.')
