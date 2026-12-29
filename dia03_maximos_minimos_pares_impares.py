# Ask the user for three numbers
num1, num2, num3 = map(int, input("Ingresa tres números diferentes y separados por espacio: ").split())
# Check if the numbers are different
while True:
    if num1 == num2 or num1 == num3 or num2 == num3:
        print(f"Los números son {num1}, {num2}, {num3} y ninguno debe ser igual. Intenta de nuevo.")
        num1, num2, num3 = map(int, input("Ingresa tres números diferentes y separados por espacio: ").split())
    else:
        break
print(f"Los números son: {num1}, {num2}, {num3}, todos son diferentes y es correcto")
# Get the mayor, minor and mmiddle number
if num1 > num2 and num1 > num3:
  mayor_abs = num1
elif num2 > num1 and num2 > num3:
  mayor_abs = num2
else:
  mayor_abs = num3
if num1 < num2 and num1 < num3:
  minor_abs = num1
elif num2 < num1 and num2 < num3:
  minor_abs = num2
else:
  minor_abs = num3
middle_abs = num1 + num2 + num3 - mayor_abs - minor_abs
# Print the results
print(f"El numero mayor es: {mayor_abs} y es {'par' if mayor_abs % 2 == 0 else 'impar'}")
print(f"El numero menor es: {minor_abs} y es {'par' if minor_abs % 2 == 0 else 'impar'}")
print(f"Y el numero que resta es: {middle_abs} y es {'par' if middle_abs % 2 == 0 else 'impar'}")