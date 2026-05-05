def pedir_notas():
    notas = []

    while True:
        entrada = input("Ingresá una nota (0 a 10) o 'fin' para terminar: ")

        if entrada.lower() == "fin":
            break

        try:
            nota = float(entrada)

            if 0 <= nota <= 10:
                notas.append(nota)
            else:
                print("La nota debe estar entre 0 y 10")

        except ValueError:
            print("Ingresa un número válido")

    return notas


def main():
    notas = pedir_notas()

    if len(notas) == 0:
        print("No ingresaste notas")
        return

    promedio = sum(notas) / len(notas)

    print(f"Tu promedio es: {promedio:.2f}")


if __name__ == "__main__":
    main()