def main():
    uin = input("Give a number to square: ")
    print(f"The answer is {square(uin)}")

def square(n):
    if not isinstance(n,(int,float)):
        raise TypeError("Input must be a valid number.")
    return n ** 2

if __name__ == "__main__":
    main()