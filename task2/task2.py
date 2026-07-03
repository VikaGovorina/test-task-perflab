import sys
from decimal import Decimal


def eval_position(center_x, center_y, r1, r2, x, y):
    left = (x - center_x) ** 2 / r1 + (y - center_y) ** 2 / r2

    if left == Decimal('1'):
        return 0
    elif left < 1:
        return 1
    else:
        return 2


def main():
    if len(sys.argv) != 3:
        print("Must be 2 args: file1, file2")
        return

    file_el, file_p = sys.argv[1:]

    with open(file_el, 'r', encoding='utf-8') as f1:
        center_x, center_y = map(Decimal, f1.readline().split())
        r1, r2 = map(Decimal, f1.readline().split())

    r1_squared, r2_squared = r1 ** 2, r2 ** 2

    with open(file_p, 'r', encoding='utf-8') as fp:

        for line in fp:
            if not line.strip():
                continue

            x, y = map(Decimal, line.split())

            res = eval_position(center_x, center_y, r1_squared, r2_squared, x, y)
            print(res)


if __name__ == '__main__':
    main()
