import sys

N, x = sys.stdin.readline().split()
N = int(N)
x = float(x)

coefficients = [float(sys.stdin.readline().strip()) for _ in range(N)]

derivative_value = sum((i + 1) * coefficients[i] * (x ** i) for i in range(N - 1))

print(f"{derivative_value:.3f}")

