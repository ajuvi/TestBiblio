# from pantalla import mostrar_llibres, inserir_llibre
import pantalla as p

def mostrar_menu():
    print("1. Mostrar llibres")
    print("2. Inserir llibre")
    print("3. Importar llibres fake")
    print("0. Sortir")

def main():
    op = 1
    while op != 0:
        mostrar_menu()
        op = int(input("Selecciona una opció: "))

        if op == 1:
            p.mostrar_llibres()
        elif op == 2:
            p.inserir_llibre()
        elif op == 3:
            p.importar_llibres_fake()

        print()

if __name__ == "__main__":
    main()