from Rational import Rational

class RationalList:
    def __init__(self, elements=None):
        self.elements = []
        if elements:
            for el in elements:
                self.append(el)

    def append(self, value):
        if isinstance(value, Rational):
            self.elements.append(value)
        elif isinstance(value, int):
            self.elements.append(Rational(value))
        else:
            raise TypeError("Елементом RationalList може бути лише Rational або int")

    def __getitem__(self, index):
        return self.elements[index]

    def __setitem__(self, index, value):
        if isinstance(value, (Rational, int)):
            self.elements[index] = Rational(value) if isinstance(value, int) else value
        else:
            raise TypeError("Можна записувати лише Rational або int")

    def __len__(self):
        return len(self.elements)

    def __add__(self, other):
        new_list = RationalList(self.elements)
        if isinstance(other, RationalList):
            for el in other.elements:
                new_list.append(el)
        elif isinstance(other, (Rational, int)):
            new_list.append(other)
        else:
            raise TypeError("Некоректний тип для конкатенації")
        return new_list

    def __iadd__(self, other):
        if isinstance(other, RationalList):
            for el in other.elements:
                self.append(el)
        elif isinstance(other, (Rational, int)):
            self.append(other)
        else:
            raise TypeError("Некоректний тип для +=")
        return self

    def __str__(self):
        return "[" + ", ".join(str(el) for el in self.elements) + "]"


if __name__ == '__main__':
    my_list=RationalList()
    my_list += Rational(1, 2)
    my_list += 5
    other_list = RationalList([Rational(3, 4)])
    combined = my_list + other_list
    print(combined)
    combined[1] = Rational(10, 3)
    print(combined)