import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def mostra_collegamenti(self, e):
        """
        Funzione che controlla prima se il valore dell'importo inserito sia valido (es. non deve essere una stringa) e
        poi popola "self._view.lista_visualizzazione" con le seguenti info
        * Numero di Filiali presenti
        * Numero di Collegamenti
        * Lista di Collegamenti che superano l'importo indicato come soglia
        """
        if self._view.importo_medio_minimo.value.isdigit():
            self._model.costruisci_grafo(float(self._view.importo_medio_minimo.value))
            num_filiali = self._model.get_num_nodes()
            num_collegamenti = self._model.get_num_edges()
            collegamenti = self._model.get_all_edges()
            self._view.lista_visualizzazione.controls.clear()
            self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero filiali: {num_filiali}"))
            self._view.lista_visualizzazione.controls.append(ft.Text(f"Numero collegamenti: {num_collegamenti}"))
            for i in collegamenti:
                self._view.lista_visualizzazione.controls.append(ft.Text(f"{i}"))
            self._view.update()

        else:
            self._view.show_alert("Inserire un valore numerico")
