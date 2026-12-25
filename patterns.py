"""Each function returns the pattern as a list of lines."""


def triangle(n):
    return ["*" * i for i in range(1, n + 1)]


def inverted_triangle(n):
    return ["*" * i for i in range(n, 0, -1)]


def pyramid(n):
    return [" " * (n - i) + "*" * (2 * i - 1) for i in range(1, n + 1)]


def diamond(n):
    top = pyramid(n)
    return top + top[-2::-1]


def hollow_rectangle(rows, cols):
    lines = []
    for i in range(rows):
        line = ""
        for j in range(cols):
            edge = i in (0, rows - 1) or j in (0, cols - 1)
            line += "*" if edge else " "
        lines.append(line)
    return lines


def floyd(n):
    lines, number = [], 1
    for i in range(1, n + 1):
        row = []
        for _ in range(i):
            row.append(str(number))
            number += 1
        lines.append(" ".join(row))
    return lines


def pascal(n):
    lines, row = [], [1]
    for _ in range(n):
        lines.append(" ".join(str(x) for x in row))
        row = [1] + [row[i] + row[i + 1] for i in range(len(row) - 1)] + [1]
    return lines
