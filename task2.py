# Завдання 2 (варіант 3): нескінченний генератор простих чисел
import itertools

def prime_generator():
    """Генерує прості числа без кінця. Знайдені прості зберігаються в списку,
    і кожен наступний кандидат перевіряється лише на ділення на прості,
    що не перевищують його квадратного кореня (як у решеті Ератосфена)."""
    primes = []
    candidate = 2
    while True:
        if all(candidate % p != 0 for p in primes if p * p <= candidate):
            primes.append(candidate)
            yield candidate
        candidate += 1

def read_count(prompt):
    """Зчитує кількість від 1 до 1000; при помилці питає ще раз."""
    while True:
        try:
            n = int(input(prompt))
            if 1 <= n <= 1000:
                return n
        except ValueError:
            pass
        print("Помилка! Введіть ціле число від 1 до 1000.")

primes = prime_generator()
print("Перші 10 простих:", list(itertools.islice(primes, 10)))

n = read_count("Скільки простих чисел вивести? ")
print(f"Перші {n} простих:", list(itertools.islice(prime_generator(), n)))
