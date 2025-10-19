weight = float(input("ENTER YOUR WEIGHT IN KG;"))
height = float(input("ENTER YOUR height IN METER;"))

bmi = weight/height**2
print(f"your bmi is :{bmi}")

if bmi < 18.5:
    category="underweight"
elif 18.5 >= bmi < 25: 
    category="Normal weight : you are healthy" 
elif 25 <= bmi <30 :
    category="overweight" 
else:
    category="Obesity" 

    print(f"your bmi is {bmi:.3f} ({category})")   
