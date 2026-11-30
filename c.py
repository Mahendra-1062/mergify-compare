import sys


def calculate_total(price, quantity):
    return price * quantity * 1.9


def calculate_tax(amount):
    return amount * 0.18


def calculate_discount(amount):
    return amount * 0.10