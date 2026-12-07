import random
list1 = [*range(1,101)]
list2 = [*range(1,101)]
operator = ["+","-","x","/"]
ques = 1
score = 0
print("Welcome to the Maths Quiz!!!")
print()
print('''|   Rules And Regulations!!!        |
| There Will be 10 questions.       |
| Each Question carry 10 Point.     |
| Maximum Score is 100.             |
| In case your answer is in decimal |
| kindly type the closest Integer.  |''')
print()
print("Lets Begin:>>>")
print()
while ques <=10 :
    num1 = random.choice(list1)
    num2 = random.choice(list2)
    Operator = random.choice(operator)
    level = float(input(f"{ques}. {num1} {Operator} {num2}= "))
    if Operator == "+":
        correct_ans = int(num1 + num2)
        if level == correct_ans:
            print("Bravo! Your Answer is correct")
            score += 10
            ques += 1
            print("Your new score is ",score)
        else:
            print("Oops! You made a mistake, Better luck next time")
            score == score
            ques += 1
            print("Your score still remains ",score)
    elif Operator == "-":
        correct_ans = int(num1 - num2)
        if level == correct_ans:
            print("Bravo! Your Answer is correct")
            score += 10
            ques += 1
            print("Your new score is ",score)
        else:
            print("Oops! You made a mistake, Better luck next time")
            score == score
            ques += 1
            print("Your score still remains ",score)
    elif Operator == "x":
        correct_ans = int(num1 * num2)
        if level == correct_ans:
            print("Bravo! Your Answer is correct")
            score += 10
            ques += 1
            print("Your new score is ",score)
        else:
            print("Oops! You made a mistake, Better luck next time")
            score == score
            ques += 1
            print("Your score still remains ",score)
    elif Operator == "/":  
        correct_ans = int(num1 // num2)
        if level == correct_ans:
            print("Bravo! Your Answer is correct")
            score += 10
            ques += 1
            print("Your new score is ",score)
        else:
            print("Oops! You made a mistake, Better luck next time")
            score == score
            ques += 1
            print("Your score still remains ",score)
print(f"So Therefore Your Final Score Is : {score}!!!")
if score == 100:
    print("Congractulations you got the maximum score!Your Maths is Awesome")
elif score >= 80:
    print("Excellent!You performed very well!")
elif score >= 60:
    print("Great! You did quite good!")
elif score >=40:
    print("Nice try! But need more practice of Maths!")
else:
    print("Bad Score! Needs a lot of practice of Calculations")
