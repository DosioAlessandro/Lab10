from database.DB_connect import DBConnect
from model.filiale import Filiale


class DAO:
    """
        Implementare tutte le funzioni necessarie a interrogare il database.
        """

    @staticmethod
    def get_bonifici():
        cnx = DBConnect.get_connection()
        result = []
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """select least(id_filiale_origine, id_filiale_destinazione) as filiale_1, greatest(id_filiale_origine, id_filiale_destinazione) as filiale_2, count(*) as numero_bonifici, sum(importo) as importo_tot
                from bonifico
                group by least(id_filiale_origine, id_filiale_destinazione), greatest(id_filiale_origine, id_filiale_destinazione)"""
        try:
            cursor.execute(query)
            for row in cursor:
                result.append(row)
        except Exception as e:
            print(f"Errore durante la query get_bonifici: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result

    @staticmethod
    def get_filiali():
        cnx = DBConnect.get_connection()
        result = {}
        if cnx is None:
            print("❌ Errore di connessione al database.")
            return None

        cursor = cnx.cursor(dictionary=True)
        query = """select * from filiale"""
        try:
            cursor.execute(query)
            for row in cursor:
                filiale = Filiale(**row)
                result[filiale.id] = filiale
        except Exception as e:
            print(f"Errore durante la query get_bonifici: {e}")
            result = None
        finally:
            cursor.close()
            cnx.close()

        return result