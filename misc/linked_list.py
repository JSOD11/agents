class Node:
    def __init__(self, val, child):
        self.val = val
        self.child = child


def main():
    n3 = Node(3, None)
    n2 = Node(2, n3)
    n1 = Node(1, n2)
    n0 = Node(0, n1)

    n = n0
    while n.child:
        print(n.val, "->", end=" ")
        n = n.child
    print(n.val)


if __name__ == "__main__":
    main()
