name = input("What's your name? : ")
age = int(input("How old are you? : "))

print(f"Hello, {name}!")
print(f"You are {age} years old.")

if age >= 18:
    print("You are an adult.")
else:
    print("You are not an adult")