from src.model.edad_model import EdadModel
from src.view.edad_view import EdadView
from src.controller.edad_controler import EdadController

if __name__ == "__main__":
    modelo = EdadModel()
    vista = EdadView()
    controlador = EdadController(vista, modelo)

    controlador.procesar_persona()