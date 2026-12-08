print("WELCOME TO ALL-BARK-NO-BYTE CHATBOT")
print("Please enter your name below")
name = input("")
if name == "Josh":
    print("give me an A please!")
    print("How are you doing today?")
    day = input("")
    print(f"I feel the same way. Some days are just {day}!")
    print("What's your favorite part about CT8?")
    favourite_part_Josh = input("")
    print(f"Wow! {favourite_part_Josh} is my favorite too! Sounds like we have a lot in common!")
    print(f"What's your favorite part about {favourite_part_Josh}?")
    favourite_part_squared_Josh = input("")
    print(f"I know a lot of people love {favourite_part_squared_Josh} in {favourite_part_Josh}")
    print(f"why do you like {favourite_part_squared_Josh}?")
    reason = input("")
    print(f"that's a really good reason. You seem like the type who would love {favourite_part_squared_Josh} in {favourite_part_Josh} because {reason}!")
else:
    print(f"hello {name}. How are you doing today?")
    day = input("")
    print(f"I feel the same way. Some days are just {day}!")
    print("What's your favorite subject at school?")
    favourite_subject = input("")
    print(f"Wow! {favourite_subject} is my favorite too! Sounds like we have a lot in common!")
    print(f"What's your favorite part about {favourite_subject}?")
    favourite_part = input("")
    print(f"I know a lot of people love {favourite_part} in {favourite_subject}")
    print(f"why do you like {favourite_part}?")
    reason = input("")
    print(f"that's a really good reason. You seem like the type who would love {favourite_part} in {favourite_subject} because {reason}!")
print("What's the meaning of life?")
answer = input("")
if answer == "42":
    print("Great book lol")
else: 
    print("Wrong! It's 42!")
print("Quiz time! PLEASE write all answers correctly spelled and capitalized!")
score = 0
print("1. what is the capital of Chile?")
answer2 = input("")
if answer2 == "Santiago":
   score = score+1
print("2. Which country was Bosnia part of before the 1990s?")
answer3 = input("")
if answer3 == "Yugoslavia":
    score = score+1
print("3. I am a country that has been occupied by Japan, Spain, and the United States. Who am I?")
answer4 = input("")
if answer4 == "The Philippines":
    score = score+1
print("4. This roller coaster is set to open in 2027, featuring a world's-first upside-down launch and spinning cars, close to Josh's childhood home, and themed to the mythology of a country mentioned in these questions.")
answer5=input("")
if answer5 == "Bakunawa":
    score = score+1
print("5. This swimmer holds the top 20 times of all time in their event.")
answer6 = input("")
if answer6 == "Katie Ledecky":
    score = score+1
print("6. The most famous 3 numbers in all of track and field, and maybe all of sports")
answer7 = input("")
if answer7 == "9.58":
    score = score+1
print("7. This Geometry dash player who was the top player at the time was exposed by fellow player Paqoe in 2023 for using hacks to beat many top levels, shocking the community.")
answer8 = input("")
if answer8 == "SpaceUK":
    score = score+1
print("8. Which amusement park has this tagline: the roller coaster capital of the world?")
answer9 =input("")
if answer9 == "Cedar Point":
    score = score+1
print("9. Cedar point opened 3 coasters that broke a major height barrier. Magnum XL-200 in 1989 was the first roller coaster over 200 feet, and Top Thrill Dragster was the first over 400. Which Cedar Point coaster was the first over 300?")
answer10= input("")
if answer10 == "Millenium Force":
    score = score+1
print("10. Last question! What is the current second tallest roller coaster in the world?")
answer11 = input("")
if answer11 == "Top Thrill 2":
    score = score+1
if score<10:
    score_goal = score+1
    print(f"{score}/10. That's okay. Study up and you'll get a {score_goal} next time!")
else:
    print("Wow! a perfect score! You are so smart.")
print("Goodbye!")

