from src.model.contador_model import Contador_model
from src.view.contador_view import Contador_view
from src.controller.contador_controller import Contador_controller

if __name__ == "__main__":
    modelo = Contador_model()
    vista = Contador_view()
    controlador = Contador_controller(vista, modelo)

    controlador.procesar_persona()