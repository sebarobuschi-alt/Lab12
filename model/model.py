import networkx as nx

from database.dao import DAO


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self._lista_magazzini = []
        self._dizionario_magazzini = {}
        self.grafo = nx.Graph()


    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        if len(self._lista_magazzini) != 0:
            pass
        else:
            for m in DAO.read_all_magazzini():
                self._lista_magazzini.append(m)
            for m in self._lista_magazzini:
                self._dizionario_magazzini[m.id] = m


        for e in DAO.get_all_magazzini(year):
            u = self._dizionario_magazzini[e["id_magazzino1"]]
            v = self._dizionario_magazzini[e["id_magazzino2"]]

            if e['tipo_strada'] == "statale":
                p = float(e['distanza']) * 1.5

            elif e['tipo_strada'] == "autostrada":
                p = float(e['distanza']) * 1

            elif e['tipo_strada'] == "sterrata":
                p = float(e['distanza']) * 2

            self.grafo.add_edge(u,v,peso = p)
        return self.grafo



    def get_edges_weight_min_max(self):
        """
        Restituisce min e max peso degli archi nel grafo
        :return: il peso minimo degli archi nel grafo
        :return: il peso massimo degli archi nel grafo
        """
        pesi = [data['peso'] for u, v, data in self.grafo.edges(data=True)]
        if pesi :
            peso_min = min(pesi)
            peso_max = max(pesi)
        return peso_min,peso_max

    def count_edges_by_threshold(self, soglia):
        """
        Conta il numero di archi con peso < soglia e > soglia
        :param soglia: soglia da considerare nel conteggio degli archi
        :return minori: archi con peso < soglia
        :return maggiori: archi con peso > soglia
        """
        pesi = [data['peso'] for u,v,data in self.grafo.edges(data = True)]
        minori = 0
        maggiori = 0
        if pesi :
            for peso in pesi:
                if peso < soglia:
                    minori += 1
                elif peso > soglia:
                    maggiori += 1
        return f"minori: {minori}, maggiori: {maggiori}"

    """Implementare la parte di ricerca del cammino minimo"""
    # TODO
