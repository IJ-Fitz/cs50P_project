def main():
    uin = input("Give a number to square: ")
    print(f"The answer is {square(uin)}")

def square(n):
    if not isinstance(n,(int,float)):
        raise TypeError("Input must be a valid number.")
    return n ** 2

def get_cal(item="chicken"):
    '''
    this would the calorie list from the csv file\n
    once open it loops through the user input and checks if it's in list\n
    if yes does the math else closes and says nope
    '''
    with open("calorie.csv" , "r"):
        ...

def cal_input():
    '''
    This gets the input for cal calculator
    gets name and the grams
    '''
    ...

def self_calc(amount:int,cals:int):
    '''
    A calculator for calories\n
    user input the weight of item and the calorie per whatever
    
    :param amount: Amount of item
    :type amount: int
    :param cals: The calorie amount
    :type cals: int
    '''
    ...


if __name__ == "__main__":
    main()