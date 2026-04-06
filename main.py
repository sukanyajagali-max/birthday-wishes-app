import random
from datetime import datetime

print("🎂 Welcome to Birthday Wishes Generator 🎉\n")

# Step 1: Take user input
name = input("Enter name: ")
relation = input("Enter relation (friend/brother/sister/other): ")

# Step 2: Different wishes for each relation
friend_wishes = [
    f"🎉 Happy Birthday {name}! You are an amazing friend!",
    f"🥳 Hey {name}, may your day be full of fun and laughter!",
    f"🎂 {name}, lucky to have you as my friend!"
]

brother_wishes = [
    f"💪 Happy Birthday {name}! You are my strength!",
    f"🎉 {name}, best brother ever! Stay awesome!",
    f"🔥 Cheers to you {name}, my strong brother!"
]

sister_wishes = [
    f"💖 Happy Birthday {name}! You are so special!",
    f"🌸 {name}, sweetest sister ever!",
    f"🎂 {name}, may your life be full of happiness!"
]

general_wishes = [
    f"🎉 Happy Birthday {name}! Have a wonderful day!",
    f"🎂 Wishing you success and happiness, {name}!",
    f"🥳 Enjoy your special day, {name}!"
]

# Step 3: Choose message based on relation
if relation.lower() == "friend":
    message = random.choice(friend_wishes)
elif relation.lower() == "brother":
    message = random.choice(brother_wishes)
elif relation.lower() == "sister":
    message = random.choice(sister_wishes)
else:
    message = random.choice(general_wishes)

# Step 4: Print output
print("\n🎁 Your Birthday Message 🎁")
print("----------------------------------")
print(message)
print("----------------------------------")

# Step 5: Save message to file with date & time
with open("birthday_wishes.txt", "a",
encoding="utf-8") as file:

 print("\nMessage saved to file successfully!")