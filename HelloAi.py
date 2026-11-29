print("hello i am ai bot what is your name")

name = input("Please enter your name: ")
print("nice to meet you", name)

print("What is your mood good or bad?")

mood = input("enter your mood")
mood = mood.lower()

if mood == "good":
    print("I am glad to hear that", name)
elif mood == "bad":
    print("I am sorry to hear that", name)
else:
    print("i see it is sometimes hard to put feelings into words", name)

print(f"it was nice chatting with you {name}, goodbye")    
