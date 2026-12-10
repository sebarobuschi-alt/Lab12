import copy

import networkx as nx

from database.dao import DAO
from model.magazzino import Magazzino


class Model:
    def __init__(self):
        """Definire le strutture dati utili"""
        self._lista_magazzini = []
        self._dizionario_magazzini = {}
        self.grafo = None


    def build_weighted_graph(self, year: int):
        """
        Costruisce il grafo pesato dei magazzini considerando solo le rotte con campo `anno` <= year passato
        come argomento.
        Il peso del grafo è dato dal prodotto "distanza * fattore_strada"
        """
        if len(self._lista_magazzini) != 0:
            pass
        else:

            self._lista_magazzini = DAO.read_all_magazzini()
            for m in self._lista_magazzini:
                self._dizionario_magazzini[m.id] = m


        self.grafo = nx.Graph()
        self.grafo.clear()
        for e in DAO.get_all_magazzini(year):
            p = 0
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
        if self.grafo is None:
            return None,None
        pesi = [data['peso'] for u, v, data in self.grafo.edges(data=True)]
        if pesi:
            peso_min = min(pesi)
            peso_max = max(pesi)
            return peso_min, peso_max
        else:
            return None, None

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
        return minori, maggiori
    """Implementare la parte di ricerca del cammino minimo"""
    def ricerca_cammino(self,soglia):
        grafo_filtrato = nx.Graph()
        for (u,v,data) in self.grafo.edges(data = True):
            if data['peso'] > float(soglia):
                grafo_filtrato.add_edge(u,v,peso = data['peso'])

        self._miglior_percorso = []
        self._miglior_peso = float('inf')

        def ricorsione(parziale,peso_corrente):
            if len(parziale) > 2 and peso_corrente < self._miglior_peso:
                self._miglior_percorso = copy.deepcopy(parziale)
                self._miglior_peso = peso_corrente
            else:
                if peso_corrente >= self._miglior_peso:
                    return
                ultimo_nodo = parziale[-1]
                for vicino in grafo_filtrato.neighbors(ultimo_nodo):
                    if vicino not in parziale:
                        p = grafo_filtrato[ultimo_nodo][vicino]['peso']
                        parziale.append(vicino)
                        ricorsione(parziale,p)
                        parziale.pop()

        for nodo_sorgente in grafo_filtrato.nodes():
            ricorsione([nodo_sorgente],0)

        return self._miglior_percorso












