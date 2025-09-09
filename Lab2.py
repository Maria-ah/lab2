# Function 1: Calculate the height of the ball after time t
# This function should take the initial height h0 and time t as inputs, and return the height at time t.
def calculate_height(h0, t):
    g = 9.81  # Acceleration due to gravity in m/s^2
    height = h0 - 0.5 * g * t**2
    return height  # Height cannot be negative

# calling my calculate height function (1 second, 50m)
t = int(input("Enter time (s): "))
h0 = int(input("Enter initial height (m): "))
print(f"Height after {t} seconds: {calculate_height(h0, t)} m")

# calling my calculate height function 2 second, 50m)
t = int(input("Enter time (s): "))
h0 = int(input("Enter initial height (m): "))
print(f"Height after {t} seconds: {calculate_height(h0, t)} m")

# calling my calculate height function 3 second, 50m)
t = int(input("Enter time (s): "))
h0 = int(input("Enter initial height (m): "))
print(f"Height after {t} seconds: {calculate_height(h0, t)} m")

# Function 2: Calculate the distance traveled by the car
# This function should take the time t as input and return the distance traveled by the car.
def calculate_car_distance(t):
    speed = 20  # Speed of the car in m/s
    return speed * t

# calling my calulate distance function 1 second
t = int(input("Enter time (s): "))
print(f"Enter time (s): {t}")
print(f"Distance traveled by the car after {t} seconds: {calculate_car_distance(t)} m")

# calling my calulate distance function 2 second
t = int(input("Enter time (s): "))
print(f"Enter time (s): {t}")
print(f"Distance traveled by the car after {t} seconds: {calculate_car_distance(t)} m")

# calling my calulate distance function 3 second
t = int(input("Enter time (s): "))
print(f"Enter time (s): {t}")
print(f"Distance traveled by the car after {t} seconds: {calculate_car_distance(t)} m")