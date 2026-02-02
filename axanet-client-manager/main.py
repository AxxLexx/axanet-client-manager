import os

CLIENTS_DIR = "clients"
clients_table = {}

def load_clients():
    if not os.path.exists(CLIENTS_DIR):
        os.makedirs(CLIENTS_DIR)
    for file in os.listdir(CLIENTS_DIR):
        name = file.replace(".txt", "")
        clients_table[name] = os.path.join(CLIENTS_DIR, file)

def create_client():
    name = input("Nombre del cliente: ")
    service = input("Servicio solicitado: ")

    filename = f"{CLIENTS_DIR}/{name}.txt"
    with open(filename, "w") as file:
        file.write(f"Cliente: {name}\n")
        file.write(f"Servicios:\n- {service}\n")

    clients_table[name] = filename
    print("✅ Cliente creado correctamente.")

def read_client():
    name = input("Nombre del cliente a consultar: ")
    if name in clients_table:
        with open(clients_table[name], "r") as file:
            print("\n" + file.read())
    else:
        print("❌ Cliente no encontrado.")

def update_client():
    name = input("Nombre del cliente a actualizar: ")
    if name in clients_table:
        new_service = input("Nuevo servicio a agregar: ")
        with open(clients_table[name], "a") as file:
            file.write(f"- {new_service}\n")
        print("✅ Cliente actualizado.")
    else:
        print("❌ Cliente no encontrado.")

def delete_client():
    name = input("Nombre del cliente a eliminar: ")
    if name in clients_table:
        os.remove(clients_table[name])
        del clients_table[name]
        print("🗑️ Cliente eliminado.")
    else:
        print("❌ Cliente no encontrado.")

def show_clients():
    print("\nClientes registrados:")
    for client in clients_table:
        print("-", client)

def menu():
    while True:
        print("\n--- SISTEMA AXANET ---")
        print("1. Crear cliente")
        print("2. Consultar cliente")
        print("3. Actualizar cliente")
        print("4. Eliminar cliente")
        print("5. Ver lista de clientes")
        print("6. Salir")

        option = input("Seleccione una opción: ")

        if option == "1":
            create_client()
        elif option == "2":
            read_client()
        elif option == "3":
            update_client()
        elif option == "4":
            delete_client()
        elif option == "5":
            show_clients()
        elif option == "6":
            break
        else:
            print("❌ Opción inválida.")

if __name__ == "__main__":
    load_clients()
    menu()
