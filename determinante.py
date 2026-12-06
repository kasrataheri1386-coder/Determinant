
def det(a):
    n = len(a)

    if n == 1:
        return a[0][0]

    if n == 2:
        return a[0][0]*a[1][1] - a[0][1]*a[1][0]

    s = 0

    for j in range(n):
        b = []

        for i in range(1, n):
            row = []
            for k in range(n):
                if k != j:
                    row.append(a[i][k])
            b.append(row)

        if j % 2 == 0:
            s += a[0][j] * det(b)
        else:
            s -= a[0][j] * det(b)

    return s


n = int(input())
a = []

for i in range(n):
    a.append(list(map(int, input().split())))

print(det(a))
