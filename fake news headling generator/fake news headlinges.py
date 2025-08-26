import random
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