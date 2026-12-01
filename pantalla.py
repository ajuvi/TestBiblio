#from biblioteca import consultar_llibres
import biblioteca as biblio

def mostrar_llibres():
    llibres = biblio.consultar_llibres()

    for llibre in llibres:
        print(llibre["titol"], llibre["autor"])