from modulos.modelos import Cliente, ClientePremium, ClienteCorporativo
from modulos.gestor import GestorClientes
from modulos.validaciones import ValidationError

def menu():
    gestor = GestorClientes()
    
    print("--- GIC: Gestor Inteligente de Clientes ---")
    try:
        c1 = ClientePremium(1, "Juan Perez", "juan@tech.com", "123456789", 15)
        c2 = ClienteCorporativo(2, "Ana Gomez", "ana@empresa.com", "987654321", "Google")
        c3 = ClienteCorporativo(3, "Rodrigo Donoso", "rodrigo@empresa.com", "12345678", "Talento Digital")
        
        gestor.agregar_cliente(c1)
        gestor.agregar_cliente(c2)
        gestor.agregar_cliente(c3)

        
        for c in gestor.clientes:
            print(c)
            print(f"Beneficios: {c.obtener_beneficios()}")
            
        gestor.guardar_a_json()

    except ValidationError as e:
        print(f"Error de validación: {e}")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    menu()