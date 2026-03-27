import random

mcqs = [
    {
        "question": "What is the brain of Computer?",
        "options": {"a": "CPU", "b": "RAM", "c": "ROM", "d": "SSD"},
        "answer": "a"
    },
    {
        "question": "In which part CPU stores data?",
        "options": {"a": "CPU", "b": "RAM", "c": "ROM", "d": "SSD"},
        "answer": "b"
    },
    {
        "question": "select input device?",
        "options": {"a": "Keyboard", "b": "mouse", "c": "both a & b", "d": "Ram"},
        "answer": "c"
    },
    {
        "question": "select output device?",
        "options": {"a": "Monitor", "b": "Speaker", "c": "Printer", "d": "All of these"},
        "answer": "d"
    },
]

score = 0

random.shuffle(mcqs)

for i in mcqs:
    print(i["question"])

    option_list = list(i["options"].items())
    random.shuffle(option_list)

    for key, val in option_list:
        print(f"{key}) {val}")

    user = input("Select correct option: ").lower().strip()

    if not user or not user.isalpha():
        print("Invalid user.")
        continue

    if user not in i["options"]:
        print("User option is not available.")
        continue

    if user == i["answer"]:
        print("Correct.")
        score += 10
    else:
        print("Wrong.")

avg = (score / (len(mcqs) * 10)) * 100
grade = None
if(avg >= 92):grade="A+"
elif(avg >= 85):grade="A-"
elif(avg >= 75):grade="B+"
elif(avg >= 70):grade="B-"
elif(avg >= 65):grade="C+"
elif(avg >= 60):grade="C-"
elif(avg >= 55):grade="D+"
elif(avg >= 50):grade="D-"
else:grade="F"


print("=/============:- Result -:=============/=")
print(f"Total Score: {len(mcqs)*10} | Obt.: {score}")
print(f"Average: {avg:.2f}%")
print(f"Grade: {grade}")



