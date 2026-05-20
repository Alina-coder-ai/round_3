
Question1 = [
    {
        "question1": "1. What does CPU stand for?" ,
        "options": [
            "a) Central Process Unit",
            "b) Central Processing Unit",
            "c) Computer Personal Unit",
            "d) Central Processor Utility"
        ]
    }
]
Question2 = [
    {
        "question2": "2. What is the primary function of RAM in a computer?" ,
        "options": [
            "a) To store data permanently",
            "b) To process data",
            "c) To temporarily store data for quick access",
            "d) To manage power supply"
        ]
    }
]
Question3 = [
    {
        "question3": "3. Which of the following is an example of an input device?" ,
        "options": [
            "a) Monitor",
            "b) Keyboard",
            "c) Printer",
            "d) Speaker"
        ]
    }
]
interface = input("Do you want to take the quiz? (yes/no): ")
print(Question1)
if Question1:
    answer1 = input("Enter your answer for question 1: ")
    if answer1.lower() == "b":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is b) Central Processing Unit.")

print(Question2)
if Question2:
    answer2 = input("Enter your answer for question 2: ")
    if answer2.lower() == "c":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is c) To temporarily store data for quick access.")

print(Question3)
if Question3:
    answer3 = input("Enter your answer for question 3: ")
    if answer3.lower() == "b":
        print("Correct!")
    else:
        print("Incorrect. The correct answer is b) Keyboard.")