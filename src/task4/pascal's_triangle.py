def pascal_triangle(n):
    triangle = []
    for row in range(n):
        current_row = [1]
        if triangle:
            last_row = triangle[-1]
            current_row.extend([last_row[i] + last_row[i + 1] for i in range(len(last_row) - 1)])
            current_row.append(1)
        triangle.append(current_row)
    return triangle

n = input("n: ").strip()
if n.isdigit() and int(n) > 0:
    n = int(n)
    result = pascal_triangle(n)
    for row in result:
        print(" ".join(map(str, row)))
else:
    print("Natural son kutilgan edi")
