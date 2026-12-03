from database.DB_connect import DBConnect
from model.station import Station
from model.tratta import Tratta

class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """
    # TODO
    @staticmethod
    def get_all_stations():
        cnx = DBConnect.get_connection()
        cursore = cnx.cursor(dictionary=True)
        cursore.execute("select * from stazione")
        result = []
        for row in cursore:
            result.append(Station(**row))
        return result
    @staticmethod
    def get_all_tratte():
        cnx = DBConnect.get_connection()
        cursore = cnx.cursor(dictionary=True)
        cursore.execute("select * from tratta")
        result = []
        for row in cursore:
            result.append(Tratta(**row))
        return result


