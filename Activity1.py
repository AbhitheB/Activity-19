import math

angle = float(input("Enter angle in degrees: "))

# Convert degrees to radians
radians = math.radians(angle)

# Calculate trigonometric values
print("Sine:", math.sin(radians))
print("Cosine:", math.cos(radians))
print("Tangent:", math.tan(radians))
