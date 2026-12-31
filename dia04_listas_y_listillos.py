# Ask the user for ten numbers
print("Ingresa 10 números:")
numbers = []
while len(numbers) < 10:
    try:
        num = int(input(f"Ingresa el valor del número {len(numbers) + 1}: "))
        numbers.append(num)
    except ValueError:
        print("Entrada inválida. Por favor, ingresa solo números.")
print("Lista final:")
# Check repeated and negative numbers
for num in numbers:
    labels = []
    if num < 0:
        labels.append("NEGATIVO")
    if numbers.count(num) > 1:
        labels.append("REPETIDO")
    print(num, *labels)