from Rational import  Rational

if __name__ == '__main__':
    o=open("result.txt", "w", encoding="utf-8")
    with open("input01.txt", "r") as f:
        for line_num, line in enumerate(f, 1):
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

            print(f"Рядок {line_num}: {result} (десяткове: {result():.4f})",file=o)
    o.close()