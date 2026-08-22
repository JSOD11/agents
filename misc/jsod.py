class JSOD:
    def __init__(self):
        self.message = "JSOD!"

    def speak(self, x):
        print(self.message, x)


def main():
    jsod = JSOD()

    for i in range(3):
        jsod.speak(i)


if __name__ == "__main__":
    main()
