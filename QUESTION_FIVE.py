name = input("Enter your name: ")
weight = float(input("Enter weight in kg: "))
height = float(input("Enter height in meters: "))

if weight <= 0 or height <= 0:
    print("Error: Weight and height must be positive numbers greater than zero.")
    exit()

bmi = weight / (height ** 2)

if bmi < 18.5:
    category = "Underweight"
    advisory = "You should eat a nutritious diet to gain healthy weight."
elif bmi < 25:
    category = "Normal"
    advisory = "Maintain a balanced diet and regular exercise."
elif bmi < 30:
    category = "Overweight"
    advisory = "Consider a balanced diet and increase physical activity."
else:
    category = "Obese"
    advisory = "Seek advice from a healthcare professional for weight management."

print(f"Name: {name} | BMI: {bmi:.1f} | Category: {category} | Advisory: {advisory}")