
import sys

# If weight and height are provided as arguments, use them; else use defaults
if len(sys.argv) == 3:
    script_name = sys.argv[0]
    weight = float(sys.argv[1])   # in kilograms
    height = float(sys.argv[2])   # in meters
    print("User provided input values:")
else:
    script_name = sys.argv[0]
    weight = 70.0    # default kg
    height = 1.75    # default m
    print("No input given – using default values:")

# Calculate BMI = weight / (height × height)
bmi = weight / (height * height)

print("Script Name:", script_name)
print("Weight (kg):", weight)
print("Height (m):", height)
print("BMI:", bmi)
