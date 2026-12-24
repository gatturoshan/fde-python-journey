def final_bill(bill):
    if bill >= 1000:
        return bill * 0.90
    elif bill >= 499:
        return bill
    else:
        return bill + 50

bills = [1200, 600, 150, 2000, 80, 499]
for bill in bills:
    fb = final_bill(bill)
    print(f"Original {bill} -> Final {fb}")

def get_grade(marks):
    if marks >= 90:
        return "A"
    elif marks >= 75:
        return "B"
    elif marks >= 50:
        return "C"
    else:
        return "Fail"

marks_list = [95, 78, 45, 62, 88]
for m in marks_list:
    print(f"Marks {m} - Grade {get_grade(m)}")
