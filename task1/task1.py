import sys


def find_paths(n1, m1, n2, m2):
    ind1, ind2 = (1 + m1 - 2) % n1 + 1, (1 + m2 - 2) % n2 + 1
    path1, path2 = '1', '1'

    while ind1 != 1 or ind2 != 1:
        if ind1 != 1:
            path1 += str(ind1)
            ind1 = (ind1 + m1 - 2) % n1 + 1
        if ind2 != 1:
            path2 += str(ind2)
            ind2 = (ind2 + m2 - 2) % n2 + 1

    return path1, path2


def main():
    if len(sys.argv) != 5:
        print("Must be 4 args: n1 m1 n2 m2")
        return

    n1, m1, n2, m2 = map(int, sys.argv[1:])

    if n1 <= 0 or n2 <= 0 or m1 <= 0 or m2 <= 0:
        print("Arguments must be positive integers")
        return

    path1, path2 = find_paths(n1, m1, n2, m2)

    print(path1, path2, sep='')


if __name__ == '__main__':
    main()
