# Ask the user for their name, age, and height in meters
user_name = input("Nombre de usuario: ")
age = int(input("Edad: "))
height = float(input("Altura (en metros): "))
meters = int(height)
# Determine the correct unit for meters and centimeters
if meters == 1:
    meters_unit = "metro"
else:
    meters_unit = "metros"
centimeters = round((height-meters) * 100)
if centimeters == 1:
    centimeters_unit = "centímetro"
else:
    centimeters_unit = "centímetros"
# Print the user's name, age, and height in meters and centimeters
print(f"El usuario {user_name}, tiene {age} años y mide {height} metros.")
print(f"El usuario {user_name}, tiene {age} años y mide {meters} {meters_unit} y {centimeters} {centimeters_unit}.")