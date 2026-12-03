import networkx as nx
from database.dao import DAO
from operator import attrgetter


class Model:
    def __init__(self):
        self.G = nx.Graph()
        self.stazioni = None
        self.dict_stazioni = None
        self.tratte = None
        self.dict_tratte = None

    def get_stazioni(self):
        if self.stazioni is None:
            self.stazioni = DAO.get_all_stations()
        if self.dict_stazioni is None:
            self.dict_stazioni = {}
            for el in self.stazioni:
                self.dict_stazioni[el.id] = el

    def get_tratte(self):
        if self.tratte is None:
            self.tratte = DAO.get_all_tratte()
        if self.dict_tratte is None:
            self.dict_tratte = {}
            for el in self.tratte:
                self.dict_tratte[el.id] = el


    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        self.get_stazioni()
        self.get_tratte()
        self.G = nx.Graph()
        tratte = []
        for el in self.tratte:
            if el.anno <= year:
                tratte.append(el)
        for el in tratte:
            self.G.add_node(self.dict_stazioni[el.id_stazione1])
            self.G.add_node(self.dict_stazioni[el.id_stazione2])
            self.G.add_edge(self.dict_stazioni[el.id_stazione1], self.dict_stazioni[el.id_stazione2])





    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        return sorted(self.G.nodes(), key=attrgetter('id'))

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        componente_connessa = self.G.neighbors(node)
        contatore = 0
        for el in componente_connessa:
            contatore += 1
        return contatore

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """
        # TODO
        a = self.get_reachable_dfs_tree(start)
        a.remove_node(start)
        b = self.get_reachable_recursive(start)
        b.remove(start)
        return a

    def get_reachable_dfs_tree(self, start):
        return nx.dfs_tree(self.G, start)

    def get_reachable_recursive(self, start):
        insieme_visitate = set()
        self.ricorsion(start, insieme_visitate)
        return insieme_visitate

    def ricorsion(self, start, insieme_visitate):
        for stazione in self.G.neighbors(start):
            if stazione not in insieme_visitate:
                insieme_visitate.add(stazione)
                self.ricorsion(stazione, insieme_visitate)