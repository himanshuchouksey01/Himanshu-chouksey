"""Question 3: Job Interview Selection System

Problem statement:
A company wants to select candidates based on their graduation percentage, work experience, and technical test score.

*Ask the candidate to enter:
-Graduation percentage.
-Years of experience.
-Technical test score (out of 100).

*Selection rules:
-Graduation percentage must be at least 60%,
-If experience is 2 years or more, the technical score must be at least 60.
-If experience is less than 2 years, the technical score must be at least 80.
-If the candidate meets the required conditions, display Selected. Otherwise, display Rejected. """

marks = float(input("Enter your graduation percentage : "))
exp = int(input("Enter your experience : "))
score = int(input("Enter your technical score : "))
if marks >= 60 :

    if exp >= 2:
        if score >= 60:
            print("selected reason : 2 yr+ and tech score above 60")
        else:
            print("rejected")
    else:
        if score>=80:
            print("Selected reason is good technical score")
        else :
            print("rejected bcz low score")  
else:
    print("rejected bcz low graduation score")
        