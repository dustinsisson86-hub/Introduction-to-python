
score = int(input("Enter a number from 1-100: "))


if score >= 90:
    print("Grade: A")
elif score >= 80:
    print("Grade: B")
elif score >= 70:
    print("Grade: C")
else:
    print("Grade: F")


passed = score >= 70


if passed:
    print("congratulations!")
else:
    print("Try Again!!!")