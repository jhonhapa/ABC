
# ==========================================
# PROGRAMA: ABECEDARIO EN ESPAÑOL
# ==========================================

import string

# Abecedario español (incluye la Ñ) uppa
abecedario = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"

def mostrar_abecedario():
    print("\n===== ABECEDARIO ESPAÑOL =====\n")

    for posicion, letra in enumerate(abecedario, start=1):
        print(f"{posicion:2}. {letra}")

def mostrar_minusculas():
    print("\n===== LETRAS MINÚSCULAS =====\n")
    print(" ".join(abecedario.lower()))

def buscar_letra():
    letra = input("\nIngrese una letra: ").strip().upper()

    if len(letra) == 1 and letra in abecedario:
        posicion = abecedario.index(letra) + 1
        print(f"La letra {letra} ocupa la posición {posicion}.")
    else:
        print("Entrada inválida. Ingrese una letra del abecedario.")

def menu():
    while True:
        print("\n========= MENÚ =========")
        print("1. Mostrar abecedario")
        print("2. Mostrar letras minúsculas")
        print("3. Buscar posición de una letra")
        print("4. Salir")

        opcion = input("\nSeleccione una opción: ")

        if opcion == "1":
            mostrar_abecedario()
        elif opcion == "2":
            mostrar_minusculas()
        elif opcion == "3":
            buscar_letra()
        elif opcion == "4":
            print("Programa finalizado.")
            break
        else:
            print("Opción incorrecta. Intente nuevamente.")

# Ejecutar programa
if __name__ == "__main__":
    menu()
