# from biblioteca import consultar_llibres, insertar_llibre
import biblioteca as biblio

def mostrar_llibres():
    llibres = biblio.consultar_llibres()

    for llibre in llibres:
        print(llibre["titol"], llibre["autor"])

def inserir_llibre():
    try:
        titol = input("Introdueix el títol del llibre: ")
        autor = input("Introdueix l'autor del llibre: ")
        any_publicacio = int(input("Introdueix l'any de publicació del llibre: "))
        disponible = int(input("Introdueix si el llibre està disponible (1 o 0): "))
        biblio.insertar_llibre(titol, autor, any_publicacio, disponible)
    except ValueError:
        print("Error: L'any de publicació i la disponibilitat han de ser nombres enters.")


def importar_llibres_fake():
    try:
        quantitat = int(input("Introdueix la quantitat de llibres a afegir: "))
        biblio.importar_llibres_fake(quantitat)
        print(f"S'han afegit {quantitat} llibres correctament.")
    except ValueError:
        print("Error: La quantitat ha de ser un nombre enter.")
    except Exception as e:
        print(f"Error en afegir els llibres: {e}")