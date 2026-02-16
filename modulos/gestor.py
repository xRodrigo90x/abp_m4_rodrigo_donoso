import json
import logging

logging.basicConfig(filename='gestion_gic.log', level=logging.INFO, 
                    format='%(asctime)s - %(message)s')

class GestorClientes:
    def __init__(self, archivo="clientes.json"):
        self.archivo = archivo
        self.clientes = []

    def agregar_cliente(self, cliente):
        self.clientes.append(cliente)
        logging.info(f"Cliente agregado: {cliente.nombre} (ID: {cliente.id_cliente})")

    def guardar_a_json(self):
        data = [vars(c) for c in self.clientes]
        with open(self.archivo, 'w') as f:
            json.dump(data, f, indent=4)
        print(">> Datos guardados exitosamente en JSON.")