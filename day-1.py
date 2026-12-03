# noqa: EXE002
from collections import Counter


def file_to_list(path):
    arr = []
    with open(file=path, mode="r", encoding="utf-8") as file:
        for line in file:
            arr.append(int(line.strip()))

    return arr


# <PART 1>: find 3 most common numbers
def most_common(input):
    arr = file_to_list(input)
    c = Counter(arr)

    return c.most_common()[:3]


# </PART 1>


# <PART 2>: find 3 least common numbers
def least_common(input):
    arr = file_to_list(input)
    c = Counter(arr)

    return c.most_common()[-3:]


# </PART 2>


def multiply(items):
    res = 1
    for i, index in items:
        print(i, index)
        res *= i

    return res


print("most common:", multiply(most_common("inputs/day-1.txt")))
print("least common:", multiply(least_common("inputs/day-1.txt")))
