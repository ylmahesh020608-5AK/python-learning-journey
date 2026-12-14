print("--- Semester SGPA Estimator ---")
name = input("Enter your name: ")
sub1 = float(input("Enter expected grade points for subject 1(out of 10): "))
sub2 = float(input("Enter expected grade points for subject 2(out of 10): "))
average = (sub1 + sub2)/2
print(f"Hey {name}, your 2-subject average is: {average:.2f}")
