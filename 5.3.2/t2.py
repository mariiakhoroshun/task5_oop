from RationalList import RationalList
from Rational import Rational

if __name__ == '__main__':
    o = open("result.txt", "w", encoding="utf-8")
    for i in range(1, 4):
        f = open(f"input0{i}.txt")
        print(f"input0{i}.txt",file=o)
        r_list = RationalList()
        for line in f:
            tokens = line.split()
            for t in tokens:
                r_list += Rational(t)
        if len(r_list) == 0:
            print("Список порожній")
        total_sum = r_list[0]
        for i in range(1, len(r_list)):
            total_sum = total_sum + r_list[i]
        print(f"Загальна сума: {total_sum} ({total_sum():.4f})",file=o)
    o.close()