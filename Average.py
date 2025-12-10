
midtermExam=float(input("Enter your midterm exam's note"))

finalExam=float(input("Enter your final exam's note"))



if (midtermExam < 0 or midtermExam > 100) or (finalExam < 0 or finalExam > 100):
    print("Invalid note")
else:
    average = (midtermExam * 0.4) + (finalExam * 0.6)

    if average > 100:
        print("Invalid average value")
    elif finalExam < 50:
        print("Final exam must be above 50")
        print("Failed")
    elif 90 <= average <= 100:
        print("PASSED: AA", "Average:", average)
    elif 80 <= average < 90:
        print("PASSED: AB", "Average:", average)
    elif 70 <= average < 80:
        print("PASSED: BB", "Average:", average)
    elif 65 <= average < 70:
        print("PASSED: CB", "Average:", average)
    elif 60 <= average < 65:
        print("PASSED: CC", "Average:", average)
    elif 55 <= average < 60:
        print("PASSED: DC", "Average:", average)
    elif 50 <= average < 55:
        print("PASSED: DD", "Average:", average)
    else:
        print("FF", "Average:", average)
        print("Failed")