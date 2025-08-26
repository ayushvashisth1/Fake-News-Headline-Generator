import random
def politics():
    subjects = ["modi", "rahul gandhi", "yogi adityanath", "arvind kejriwal", "mamta banerjee" , "naveen patnaik", "nitish kumar", "shiv sena", "bjp", "congress"]
    actions = ["eating", "playing", "fighting", "dancing", "singing" , "dancing", "running", "jumping", "sleeping", "roaming"]
    objects = ["at restaurant", "in the park", "at home", "in the zoo", "at school" , "at college", "at mall", "at market", "at beach", "at temple"]
    user_input =input("do you want to generate fake news headlinges (yes/no): ")

    while user_input == "yes":
        subject = random.choice(subjects)
        action = random.choice(actions)
        object = random.choice(objects)
        print(f"{subject} is {action} {object}")
        user_input =input("do you want to generate fake news headlinges (yes/no): ")
    print("thank you for using fake news headling generator")
    if user_input == "no":
        print("thank you for using fake news headling generator")
def entertainment():
    subjects = ["sharukh khhan", "salman khan", "amir khan", "akshay kumar", "hrithik roshan" , "group of monkeys", "group of dogs", "group of cats", "group of lions", "group of tigers"]
    actions = ["eating", "playing", "fighting", "dancing", "singing" , "dancing", "running", "jumping", "sleeping", "roaming"]
    objects = ["at restaurant", "in the park", "at home", "in the zoo", "at school" , "at college", "at mall", "at market", "at beach", "at temple"]
    user_input =input("do you want to generate fake news headlinges (yes/no): ")

    while user_input == "yes":
        subject = random.choice(subjects)
        action = random.choice(actions)
        object = random.choice(objects)
        print(f"{subject} is {action} {object}")
        user_input =input("do you want to generate fake news headlinges (yes/no): ")
    print("thank you for using fake news headling generator")
    if user_input == "no":
        print("thank you for using fake news headling generator")
def animals():
    subjects = ["sharukh khhan", "salman khan", "amir khan", "akshay kumar", "hrithik roshan" , "group of monkeys", "group of dogs", "group of cats", "group of lions", "group of tigers"]
    actions = ["eating", "playing", "fighting", "dancing", "singing" , "dancing", "running", "jumping", "sleeping", "roaming"]
    objects = ["at restaurant", "in the park", "at home", "in the zoo", "at school" , "at college", "at mall", "at market", "at beach", "at temple"]
    user_input =input("do you want to generate fake news headlinges (yes/no): ")

    while user_input == "yes":
        subject = random.choice(subjects)
        action = random.choice(actions)
        object = random.choice(objects)
        print(f"{subject} is {action} {object}")
        user_input =input("do you want to generate fake news headlinges (yes/no): ")
    print("thank you for using fake news headling generator")
    if user_input == "no":
        print("thank you for using fake news headling generator")
def sports():
    subjects = ["virat kohli", "rohit sharma", "ms dhoni", "sachin tendulkar", "hardik pandya" , "cricket team", "football team", "hockey team", "basketball team", "volleyball team"]
    actions = ["eating", "playing", "fighting", "dancing", "singing" , "dancing", "running", "jumping", "sleeping", "roaming"]
    objects = ["at restaurant", "in the park", "at home", "in the zoo", "at school" , "at college", "at mall", "at market", "at beach", "at temple"]
    user_input =input("do you want to generate fake news headlinges (yes/no): ")

    while user_input == "yes":
        subject = random.choice(subjects)
        action = random.choice(actions)
        object = random.choice(objects)
        print(f"{subject} is {action} {object}")
        user_input =input("do you want to generate fake news headlinges (yes/no): ")
    print("thank you for using fake news headling generator")
    if user_input == "no":
        print("thank you for using fake news headling generator")
# if __name__ == "__main__":
#     print("welcome to fake news headling generator")
#     print("choose a category")
#     print("1.politics")
#     print("2.entertainment")
#     print("3.animals")
#     print("4.sports")
#     category = input("enter the category number: ")
#     if category == "1":
#         politics()
#     elif category == "2":
#         entertainment()
#     elif category == "3":
#         animals()
#     elif category == "4":
#         sports()
#     else:
#         print("invalid input")
def main():
    print("welcome to fake news headling generator")
    print("choose a category")
    print("1.politics")
    print("2.entertainment")
    print("3.animals")
    print("4.sports")
    category = input("enter the category number: ")
    if category == "1":
        politics()
    elif category == "2":
        entertainment()
    elif category == "3":
        animals()
    elif category == "4":
        sports()
    else:
        print("invalid input")
main()
# When you write def main():, you are only defining a function called main, but you are not calling it, so nothing happens.

# When you use:

# Python runs the code inside this block automatically when you run the script directly.

# To use def main():, you must call it:

# Summary:

# def main(): just defines a function.
# main() calls the function.
# if __name__ == "__main__": runs code when the script is executed directly.