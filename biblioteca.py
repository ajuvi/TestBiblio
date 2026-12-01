from db import DB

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

