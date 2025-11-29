"""Suma"""
def add(x, y):
    return x + y

"""Resta"""
def subtract(x, y):
    return x - y

"""Multriplicacion"""
def multiply(x, y):
    return x * y

"""Divicion"""
def divide(x, y):
    if y == 0:
        raise ValueError('No se puede dividir entre 0!')
    return x / y

print(add(10,5))
