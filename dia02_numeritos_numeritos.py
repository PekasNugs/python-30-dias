# Ask for a number between a range
main_number = int(input("Dame un número entre 10 y 20: "))
# Check if the number is between 10 and 20
while True:
    if main_number > 20:
        print("El número es mayor a 20.")
        main_number = int(input("Dame un número entre 10 y 20: "))
    elif main_number < 10:
        print("El número es menor a 10.")
        main_number = int(input("Dame un número entre 10 y 20: "))
    else:
# Print the number and the range from 1 to the number and from 30 to the number
        print(f"El número es {main_number} y es válido.")
        print(list(range(1, main_number + 1)))
        print(list(range(30, main_number -1, -1)))
        break