# Завдання 1 (варіант 7): замикання для часткового застосування (partial)
from operator import mul

def partial(func, *args, **kwargs):
    """Власна версія functools.partial: "заморожує" частину аргументів func
    і повертає нову функцію, яку викликають з рештою аргументів."""
    def wrapper(*more_args, **more_kwargs):
        # замикання пам'ятає args і kwargs з моменту створення
        return func(*args, *more_args, **{**kwargs, **more_kwargs})
    return wrapper

def power(base, exponent):
    return base ** exponent

def read_int(prompt):
    """Зчитує ціле число; при помилці питає ще раз."""
    while True:
        try:
            return int(input(prompt))
        except ValueError:
            print("Помилка! Введіть ціле число.")

square = partial(power, exponent=2)   # заморожений іменований аргумент
cube = partial(power, exponent=3)
double = partial(mul, 2)              # заморожений позиційний аргумент

print("square(5) =", square(5))
print("cube(5) =", cube(5))

x = read_int("Введіть число: ")
print(f"square({x}) = {square(x)}")
print(f"cube({x}) = {cube(x)}")
print(f"double({x}) = {double(x)}")
