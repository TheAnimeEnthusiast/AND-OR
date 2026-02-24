age = float(input("What is your age?"))

if age > 13 and age < 45:

    print("You can eat the spicy noodles!")

skill = float(input("To be specific, type 1 if you have scored above 90 in maths, type 2 if you have scored above 90 in science, and typd 3 if you have scored above 90 in both"))

if skill == 1 or skill == 2 or skill == 3:

    print("Your are smart enough to join the robotics club!")

else:

    print("Close, but we cannot admit you. Sorry!")