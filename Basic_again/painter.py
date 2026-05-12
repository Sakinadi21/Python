# Fun pattern generator: Pyramid
height = int(input("Enter pyramid height: "))
for i in range(1, height + 1):
    print(" " * (height - i) + "*" * (2 * i - 1))
