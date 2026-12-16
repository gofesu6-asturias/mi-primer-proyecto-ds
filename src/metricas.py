def max_price_book(file):
    max_price = 0
    for book in file:
        if float(book['price']) > max_price:
            max_price = float(book['price'])
        else:
            pass
    return max_price

def value_store(file):
    total_value_store = 0
    for book in file:
        total_value_store += book['price']
    return total_value_store