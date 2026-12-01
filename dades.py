#py -m pip install Faker
from faker import Faker
import random

fake = Faker('es_ES')

def generar_llibres(quantitat=10):
    llibres = []

    for _ in range(quantitat):
        llibre = {
            'titol': fake.sentence(),
            'autor': fake.name(),
            'any_publicacio': random.randint(1950, 2026),
            'disponible': random.choice([0, 1])
        }

        llibres.append(llibre)

    return llibres
