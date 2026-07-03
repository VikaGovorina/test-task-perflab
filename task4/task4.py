import sys


def find_turns(arr):
    if len(arr) == 1:
        return 0

    arr.sort()

    if len(arr) % 2 != 0:
        mid = arr[len(arr) // 2]
    else:
        mid = (arr[len(arr) // 2] + arr[len(arr) // 2 - 1]) // 2

    res = 0
    for val in arr:
        res += abs(val - mid)
        if res > 20:
            return -1

    return res


def main():
    if len(sys.argv) != 2:
        print("Must be 1 arg: input_file")
        return

    inp_file = sys.argv[1]

    with open(inp_file, 'r', encoding='utf-8') as f:
        inp_arr = [int(line.strip()) for line in f if line.strip()]

    if len(inp_arr) == 0:
        print("Должен быть непустой массив")
        return

    res = find_turns(inp_arr)
    if res == -1:
        print("20 ходов недостаточно для приведения всех элементов массива к одному числу")
    else:
        print(res)


if __name__ == '__main__':
    main()
