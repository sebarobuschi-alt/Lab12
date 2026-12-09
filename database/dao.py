from database.DB_connect import DBConnect
from model.magazzino import Magazzino
from dataclasses import dataclass
@dataclass()

class DAO:
    """
    Implementare tutte le funzioni necessarie a interrogare il database.
    """

    @staticmethod
    def read_all_magazzini():
        try:
            conn = DBConnect.get_connection()
            cursor = conn.cursor(dictionary = True)
            cursor.execute("SELECT * FROM magazzino")
            result = []
            for row in cursor.fetchall():
                m = Magazzino(**row)
                result.append(m)
            return result
        finally:
            cursor.close()
            conn.close()


    @staticmethod
    def get_all_magazzini(anno):
        try:
            conn = DBConnect.get_connection()
            cursor = conn.cursor(dictionary=True)
            query = """ SELECT id_magazzino1, id_magazzino2, r.distanza, r.tipo_strada
            FROM rotta r, magazzino m1, magazzino m2
            WHERE r.id_magazzino1 = m1.id AND r.id_magazzino2 = m2.id AND m1.id <> m2.id 
            AND r.anno <= %s
            GROUP BY r.id_magazzino1, r.id_magazzino2, r.distanza, r.tipo_strada
            
            """
            cursor.execute(query,(anno,))
            result = []
            for row in cursor.fetchall():
                result.append(row)
            return result
        finally:
            cursor.close()
            conn.close()


if __name__ == "__main__":
    for m in DAO().get_all_magazzini(1980):
        print(m)




