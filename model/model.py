from matplotlib import pyplot as plt

from database.dao import DAO
import networkx as nx

class Model:
    def __init__(self):
        self._nodes = None
        self._edges = None
        self.G = nx.Graph()

    def costruisci_grafo(self, threshold):
        """
        Costruisce il grafo (self.G) inserendo tutte le Filiali (i nodi) presenti e filtrando i Collegamenti con
        importo medio per bonifico >= threshold (euro)
        """
        if self._nodes is None:
            self._nodes = DAO.get_filiali()
        for f in self._nodes:
            self.G.add_node(self._nodes[f])
        bonifici = DAO.get_bonifici()
        self.G.remove_edges_from(list(self.G.edges()))
        for i in bonifici:
            w = float(i['importo_tot'])/float(i['numero_bonifici'])
            if w >= threshold:
                self.G.add_edge(self._nodes[i['filiale_1']], self._nodes[i['filiale_2']], peso = w)

    def get_num_edges(self):
        """
        Restituisce il numero di Collegamenti (edges) del grafo
        :return: numero di edges del grafo
        """
        self._edges = self.G.edges
        return len(self._edges)

    def get_num_nodes(self):
        """
        Restituisce il numero di Filiali (nodi) del grafo
        :return: numero di nodi del grafo
        """
        return len(self.G.nodes)

    def get_all_edges(self):
        """
        Restituisce tutti i Collegamenti (gli edges) con i corrispondenti pesi
        :return: gli edges del grafo con gli attributi (il weight)
        """
        collegamenti = []
        n = 1
        for c in self._edges:
            riga = f"{n}) [{c[0]} -> {c[1]}] -- Importo medio per bonifico: € {self.G[c[0]][c[1]]['peso']:.1f}"
            collegamenti.append(riga)
            n += 1
        return collegamenti


