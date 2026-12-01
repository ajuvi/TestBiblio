from db import DB
import dades as dades

def consultar_llibres():
    db = DB()

    try:
        sql = "SELECT * FROM Llibre"
        return db.execute_query(sql)

    finally:
        db.tancar()


def consultar_llibres_disponibles():
    db = DB()

    try:
        sql = "SELECT * FROM Llibre WHERE disponible = 1"
        return db.execute_query(sql)

    finally:
        db.tancar()


def insertar_llibre(titol, autor, any_publicacio, disponible):
    db = DB()

    try:
        sql = "INSERT INTO Llibre (titol, autor, any_publicacio, disponible) VALUES (%s, %s, %s, %s)"

        params = (titol, autor, any_publicacio, disponible)

        return db.execute_update(sql, params)

    finally:
        db.tancar()

def importar_llibres_fake(quantitat):

    llibres = dades.generar_llibres(quantitat)

    db = DB(transaccio=True)

    try:
        db.start_transaction()

        for llibre in llibres:
            sql = "INSERT INTO Llibre (titol, autor, any_publicacio, disponible) VALUES (%s, %s, %s, %s)"

            params = (
                llibre['titol'],
                llibre['autor'],
                llibre['any_publicacio'],
                llibre['disponible']
            )

            db.execute_update(sql, params)

        db.commit()
        return True

    except Exception as e:
        db.rollback()
        print(f"Error en afegir els llibres: {e}")
        return False

    finally:
        db.tancar()