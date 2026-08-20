import math

# Get coordinates from user
x1 = float(input("Enter x1: "))
y1 = float(input("Enter y1: "))
x2 = float(input("Enter x2: "))
y2 = float(input("Enter y2: "))

# Calculate distance between the two points
distance = math.sqrt(math.pow(x2 - x1, 2) + math.pow(y2 - y1, 2))

# Print answer
print(f"\nThe distance between the two points is: {distance:.2f}")


# Reflection:
# The math library makes the program easier because it already has functions for calculations. 
# The sqrt() and pow() functions help calculate the distance without having to make those functions myself.
