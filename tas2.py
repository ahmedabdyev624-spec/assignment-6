def printHellowSquare(n):
    print("*" * n)

    for i in range( n - 2):
        print("*" + " " * (n - 2) + "*")

    print("*" * n)

printHellowSquare(4)




def printInvertedPyramid(n):
    for i in range(n, 0, -1):
        print("*" * (2 * i - 1))

printInvertedPyramid(3)