from datetime import datetime

class Clientes:
    def __init__(self, nombre, direccion, telefono):
        self.nombre = nombre
        self.direccion = direccion
        self.telefono = telefono

class ClienteHabitual(Clientes):
    descuento = 0.15

class ClienteEsporadico(Clientes):
    informacion_ofertas = []

class Habitacion:
    def __init__(self, numero, precio, exterior=False):
        self.numero = numero
        self.precio = precio
        self.exterior = exterior
        self.disponible = True

class Doble(Habitacion):
    def __init__(self, numero, precio, exterior=False, cama_matrimonial=True, sauna=False, mirador=False):
        super().__init__(numero, precio, exterior)
        self.cama_matrimonial = cama_matrimonial
        self.sauna = sauna
        self.mirador = mirador

class Reserva:
    def __init__(self, cliente, habitacion, fecha_entrada, num_dias):
        self.cliente = cliente
        self.habitacion = habitacion
        self.fecha_entrada = fecha_entrada
        if num_dias <= 0:
            raise ValueError("El número de días debe ser mayor que 0")
        self.num_dias = num_dias
        precio = habitacion.precio * num_dias
        descuento = getattr(cliente, "descuento", 0)
        if descuento:
            precio *= (1 - descuento)
        self.precio_total = precio

class Hotel:
    def __init__(self, nombre, estrellas):
        self.nombre = nombre
        self.estrellas = estrellas
        self.habitaciones = []
        self.reservas = []

    def consultar_habitaciones(self, tipo="todas"):
        tipo = tipo.lower()
        if tipo not in ("simple", "doble", "todas"):
            raise ValueError("Tipo inválido. Use 'simple', 'doble' o 'todas'.")
        disp = [h for h in self.habitaciones if h.disponible]
        if tipo == "simple":
            return [h for h in disp if not isinstance(h, Doble)]
        if tipo == "doble":
            return [h for h in disp if isinstance(h, Doble)]
        return disp

    def preguntar_precio(self, tipo):
        tipo = tipo.lower()
        if tipo not in ("simple", "doble", "todas"):
            raise ValueError("Tipo inválido. Use 'simple', 'doble' o 'todas'.")
        if tipo == "simple":
            h = [h for h in self.habitaciones if not isinstance(h, Doble)]
        elif tipo == "doble":
            h = [h for h in self.habitaciones if isinstance(h, Doble)]
        else:
            h = self.habitaciones
        return [(hab.numero, hab.precio) for hab in h]

    def preguntar_descuento_habituales(self):
        return getattr(ClienteHabitual, "descuento", 0)

    def reservar_habitacion(self, numero, cliente, fecha, dias):
        hab = next((h for h in self.habitaciones if h.numero == numero), None)
        if not hab:
            return None
        if not hab.disponible:
            return None
        r = Reserva(cliente, hab, fecha, dias)
        self.reservas.append(r)
        hab.disponible = False
        return r

    def cambiar_precio(self, tipo, precio):
        tipo = tipo.lower()
        if tipo not in ("simple", "doble"):
            raise ValueError("Tipo inválido. Use 'simple' o 'doble'.")
        c = 0
        for h in self.habitaciones:
            if (tipo == "simple" and not isinstance(h, Doble)) or (tipo == "doble" and isinstance(h, Doble)):
                h.precio = precio
                c += 1
        return c

if __name__ == "__main__":
    hotel = Hotel("Paradise", 5)
    hotel.habitaciones = [
        Habitacion(101, 50),
        Habitacion(102, 50),
        Doble(201, 80),
        Doble(202, 90, True, True, True, True)
    ]

    print("\n=== DEMO ===\n")

    print("1. Disponibles:", [h.numero for h in hotel.consultar_habitaciones()])

    print("2. Precios simples:", hotel.preguntar_precio("simple"))

    print("3. Descuento habituales:", hotel.preguntar_descuento_habituales())

    print("4. Reservas demo:")
    r1 = hotel.reservar_habitacion(101, ClienteHabitual("Maria", "Calle 1", "123"), datetime.now(), 2)
    if r1:
        print(f" Reserva habitación {r1.habitacion.numero} - ${r1.precio_total:.2f}")
    r2 = hotel.reservar_habitacion(201, ClienteEsporadico("Juan", "Calle 2", "456"), datetime.now(), 3)
    if r2:
        print(f" Reserva habitación {r2.habitacion.numero} - ${r2.precio_total:.2f}")

    changed = hotel.cambiar_precio("simple", 45)
    print(f"5. Precio cambiado en {changed} habitaciones a $45")

    print("\nCriterios validados\n")

    while True:
        print("Menú: 1=listar 2=precio 3=descuento 4=reservar 5=cambiar precio 0=salir")
        opt = input("Opción: ").strip()
        if opt == "0":
            break
        if opt == "1":
            t = input("Tipo (simple/doble/todas): ").strip()
            try:
                print([h.numero for h in hotel.consultar_habitaciones(t)])
            except ValueError as e:
                print(e)
        elif opt == "2":
            t = input("Tipo (simple/doble/todas): ").strip()
            try:
                print(hotel.preguntar_precio(t))
            except ValueError as e:
                print(e)
        elif opt == "3":
            print(hotel.preguntar_descuento_habituales())
        elif opt == "4":
            try:
                num = int(input("Número habitación: "))
                nombre = input("Nombre cliente: ")
                tel = input("Teléfono: ")
                dias = int(input("Días: "))
                cliente = ClienteEsporadico(nombre, "", tel)
                r = hotel.reservar_habitacion(num, cliente, datetime.now(), dias)
                if r:
                    print(f"Reservada {r.habitacion.numero} - ${r.precio_total:.2f}")
                else:
                    print("No se pudo reservar (no existe o no disponible)")
            except ValueError:
                print("Entrada inválida")
        elif opt == "5":
            try:
                t = input("Tipo (simple/doble): ").strip()
                p = float(input("Nuevo precio: "))
                c = hotel.cambiar_precio(t, p)
                print(f"Actualizados {c} habitaciones")
            except ValueError as e:
                print(e)
        else:
            print("Opción inválida")