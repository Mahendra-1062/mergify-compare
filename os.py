from calculator import calculate_total


def create_order(price, quantity):
    total = calculate_total(price, quantity)

    return {
        "price": price,
        "quantity": quantity,
        "total": total
    }