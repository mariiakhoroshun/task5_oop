from math import gcd

class Rational:

    def __init__(self, *args):
        if len(args)==1:
            val = args[0]
            if isinstance(val, str):
                if '/' in val:
                    parts = val.split('/')
                    self.n = int(parts[0])
                    self.d = int(parts[1])
                else:
                    self.n = int(val)
                    self.d = 1
            elif isinstance(val, int):
                self.n = val
                self.d = 1
            elif isinstance(val, Rational):
                self.n, self.d = val.n, val.d
            else:
                raise TypeError("Очікується рядок або об'єкт Rational")
        elif len(args)==2:
            if isinstance(args[0], int) and isinstance(args[1], int):
                self.n = args[0]
                self.d = args[1]
            else:
                raise TypeError("Чисельник та знаменник - цілі числа")
        else:
            raise TypeError("Введіть або два цілих числа, або 'n/d'")
        if self.d == 0:
            raise ZeroDivisionError("Denominator cannot be zero")

        self.reduce()

    def reduce(self):
        common = gcd(self.n, self.d)
        sign = 1 if self.d > 0 else -1
        self.n = (self.n // common) * sign
        self.d = abs(self.d // common)

    def __call__(self):
        return self.n / self.d

    def __getitem__(self, key):
        if key == 'n':
            return self.n
        if key == 'd':
            return self.d
        raise KeyError(f"Доступні тільки ключі 'n' та 'd', а не '{key}'")

    def __setitem__(self, key, value):
        if not isinstance(value, int):
            raise TypeError("Значення має бути цілим числом (int)")
        if key == 'n':
            self.n = value
        elif key == 'd':
            if value == 0:
                raise ZeroDivisionError("Знаменник не може бути нулем")
            self.d = value
        else:
            raise KeyError(f"Не можна змінити ключ '{key}'")
        self.reduce()

    def prepare_other(self, other):
        if isinstance(other, int):
            return Rational(other, 1)
        if isinstance(other, Rational):
            return other
        raise TypeError(f"Операція не має сенсу")

    def __add__(self, other):
        other = self.prepare_other(other)
        new_n = self.n * other.d + other.n * self.d
        new_d = self.d * other.d
        return Rational(new_n, new_d)

    def __sub__(self, other):
        other = self.prepare_other(other)
        new_n = self.n * other.d - other.n * self.d
        new_d = self.d * other.d
        return Rational(new_n, new_d)

    def __mul__(self, other):
        other = self.prepare_other(other)
        return Rational(self.n * other.n, self.d * other.d)

    def __radd__(self, other):
        return self.__add__(other)

    def __rsub__(self, other):
        return Rational(other) - self

    def __rmul__(self, other):
        return self.__mul__(other)

    def __str__(self):
        self.reduce()
        return f"{self.n}/{self.d}"

if __name__ == '__main__':
    expressions = [
        "48 + 74/40 * 64 * 93/50"
    ]
    for line in expressions:
        tokens = line.split()
        if not tokens:
            continue
        for i in range(len(tokens)):
            if tokens[i] not in "+-*":
                tokens[i] = Rational(tokens[i])
        i = 1
        while i < len(tokens):
            if tokens[i] == '*':
                left = tokens.pop(i - 1)
                op = tokens.pop(i - 1)
                right = tokens.pop(i - 1)
                res = left * right
                tokens.insert(i - 1, res)
            else:
                i += 2
        result = tokens[0]
        for i in range(1, len(tokens), 2):
            op = tokens[i]
            next_val = tokens[i + 1]
            if op == '+':
                result = result + next_val
            elif op == '-':
                result = result - next_val

        print(f"Результат: {result}")