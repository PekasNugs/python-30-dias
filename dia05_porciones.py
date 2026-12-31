# Ask the user for numbers until they enter zero
print (f"Ingresa todos los numeros que quieras y cuando ingreses un cero se detendra el ingreso de numeros")
# Get numbers from user input until they enter zero
numbers = []
while True:
    num = int(input("Ingresa un número: "))
    if num == 0:
        break
    numbers.append(num)
# Show the numbers entered
print(" ")
print(f"Los números ingresados son: {numbers}")
# Get numbers in even positions
print(f"Los numeros en posiciones pares son: {numbers[1::2]}")
# Get inverse numbers from the list
print(f"El orden inverso de la lista es: {numbers[::-1]}")
# Split the list into two halves
half = len(numbers) // 2
print(f"La primera mitad de la lista es: {numbers[:half]}")
print(f"La segunda mitad de la lista es: {numbers[half:]}")
# Get the first half of the list without the first and last element
print(f"Primera mitad sin el primer y último elemento de la lista: {numbers[:half][1:-1]}")
# Get the maximum and minimum of the second half of the list
print(f"De la seguna mitad, el maximo es: {max(numbers[half:])}, y el mínimo es: {min(numbers[half:])}")