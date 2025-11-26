import datetime
from persistencia import DB
from entidades import Empleado, Turno, Cliente


class Gestor(object):
    def __init__(self):
        self.db_clientes = DB.crear_db_clientes("clientes_historicos.csv")
        self.db_empleados = DB.crear_db_empleados("empleados_historicos.csv")
        self.db_turnos = DB.crear_db_turnos("turnos_historicos.csv")
        self.cargar_datos()
        self.contador_turnos = max(self.turnos.keys()) if self.turnos else 0
        self.contador_empleados = max(self.empleados.keys()) if self.empleados else 0

    def cargar_datos(self):
#Cargar clientes
        clientes_lista = self.db_clientes.leer_registro()
        self.clientes = {}
        for cliente in clientes_lista:
            if hasattr(cliente, 'dni'):
                self.clientes[cliente.dni] = cliente
        
#Cargar empleados
        empleados_lista = self.db_empleados.leer_registro()
        self.empleados = {}
        for empleado in empleados_lista:
            if hasattr(empleado, 'id_empleado'):
                
#Arreglo para asegurar que id_empleado es un entero
                try:
                    empleado.id_empleado = int(empleado.id_empleado)
                    self.empleados[empleado.id_empleado] = empleado
                except ValueError:
                    continue
        
        if self.empleados:
            self.contador_empleados = max(self.empleados.keys())
        else:
            self.contador_empleados = 0

#Cargar turnos
        turnos_lista = self.db_turnos.leer_registro()
        self.turnos = {}
        for turno in turnos_lista:
            if hasattr(turno, 'id_turno'):
                try:
                    # Arreglo para convertir id_turno a entero
                    id_turno_int = int(turno.id_turno)
                    turno.id_turno = id_turno_int

                    # Arreglo para convertir id_empleado a enteros
                    if hasattr(turno, 'id_empleado'):
                        turno.id_empleado = int(turno.id_empleado)

                    # Arreglo para convertir fecha y hora a objetos datetime
                    if hasattr(turno, 'fecha') and isinstance(turno.fecha, str):
                        turno.fecha = datetime.datetime.strptime(turno.fecha, "%Y-%m-%d").date()

                    if hasattr(turno, 'hora') and isinstance(turno.hora, str):
                        # Arreglo para quitar segundos si existen
                        if ':' in turno.hora and len(turno.hora.split(':')) == 3:
                            turno.hora = turno.hora[:5]  # Quitar :ss
                        turno.hora = datetime.datetime.strptime(turno.hora, "%H:%M").time()
                        
                    # Guardar usando el ID entero como clave
                    self.turnos[id_turno_int] = turno
                
                except ValueError:
                # Si hay error al convertir algunos de los arreglos sale error y continua
                    continue

        if self.turnos:
            self.contador_turnos = max(self.turnos.keys())
        else:
            self.contador_turnos = 0

    def guardar_datos(self):
        self.db_clientes.guardar_registro(list(self.clientes.values()))
        self.db_empleados.guardar_registro(list(self.empleados.values()))
        self.db_turnos.guardar_registro(list(self.turnos.values()))

#Gestion de clientes
    
    def registrar_cliente(self):
        print("\n--- REGISTRAR NUEVO CLIENTE ---")
        dni = input("DNI: ").strip()
        if dni in self.clientes:
            print("Cliente ya registrado.")
            return
        
        nombre = input("Nombre completo: ").strip()
        telefono = input("Telefono: ").strip()
        email = input("Email (opcional): ").strip()
        cliente = Cliente(dni=dni, nombre=nombre, telefono=telefono, email=email)
        
        if cliente.validar():
            self.clientes[dni] = cliente
            self.guardar_datos()
            print("Cliente registrado")
        else:
            print("Error en la validacion del cliente.")

#Gestion de empleados
    
    def agregar_empleado(self):
        print("\n--- AGREGAR NUEVO EMPLEADO ---")
        nombre = input("Nombre completo: ").strip()
        especialidad = input("Especialidad: ").strip()
        self.contador_empleados += 1
        
        empleado = Empleado(id_empleado=self.contador_empleados, nombre=nombre, especialidad=especialidad)
        self.empleados[self.contador_empleados] = empleado
        self.guardar_datos()
        print(f"Empleado agregado! ID: {self.contador_empleados}")

    def listar_empleados(self):
        print("\n--- LISTA DE EMPLEADOS ---")
        if not self.empleados:
            print("No hay empleados registrados.")
            return
        
        for empleado in self.empleados.values():
            print(empleado)

#Gestion de turnos
    
    def solicitar_turno(self):
        print("\n--- SOLICITAR TURNO ---")
        dni = input("DNI del cliente: ").strip()
        if dni not in self.clientes:
            print("Cliente no registrado.")
            return
        
        #Mostrar empleados disponibles
        print("\nEmpleados disponibles:")
        for emp in self.empleados.values():
            print(f"{emp.id_empleado}. {emp.nombre} - {emp.especialidad}")
        
        try:
            id_empleado = int(input("ID del empleado: "))
            if id_empleado not in self.empleados:
                print("Empleado no existe.")
                return
            
            fecha_str = input("Fecha (YYYY-MM-DD): ")
            fecha = datetime.datetime.strptime(fecha_str, "%Y-%m-%d").date()
            
            hora_str = input("Hora (HH:MM): ")
            hora = datetime.datetime.strptime(hora_str, "%H:%M").time()
        except ValueError:
            print("Formato de fecha/hora invalido.")
            return
        
        #Confirmar disponibilidad de turno
        for turno in self.turnos.values():
            if (turno.id_empleado == id_empleado and 
                turno.fecha == fecha and 
                turno.hora == hora):
                print("Horario no disponible para este empleado.")
                return
        
        servicio = input("Servicio solicitado: ").strip()
        self.contador_turnos += 1
        
        turno = Turno(
            id_turno=self.contador_turnos,
            dni_cliente=dni,
            id_empleado=id_empleado,
            fecha=fecha,
            hora=hora,
            servicio=servicio
        )
        
        self.turnos[self.contador_turnos] = turno
        self.guardar_datos()
        print(f"Turno guardado ID: {self.contador_turnos}")

    def listar_turnos(self):
        print("\n--- LISTAR TURNOS ---")
        print("1. Todos los turnos")
        print("2. Por cliente")
        print("3. Por empleado")
        print("4. Por fecha")
        opcion = input("Seleccione opcion: ")
        
        if opcion == "1":
            if not self.turnos:
                print("No hay turnos registrados.")
                return
            for turno in self.turnos.values():
                cliente = self.clientes.get(turno.dni_cliente)
                empleado = self.empleados.get(turno.id_empleado)
                nombre_cliente = cliente.nombre if cliente else "Cliente no encontrado"
                nombre_empleado = empleado.nombre if empleado else "Empleado no encontrado"
                fecha_hora = f"{turno.fecha} {turno.hora.strftime('%H:%M')}"
                print(f"{turno.id_turno:<5} {nombre_cliente:<25} {nombre_empleado:<20} {fecha_hora:<20} {turno.servicio}")
        elif opcion == "2":
            dni = input("DNI del cliente: ").strip()
            if dni not in self.clientes:
                print("Cliente no encontrado.")
                return
            for turno in self.turnos.values():
                if turno.dni_cliente == dni:
                    print(turno, "-", self.empleados[turno.id_empleado])
        elif opcion == "3":
            try:
                id_empleado = int(input("ID del empleado: "))
                if id_empleado not in self.empleados:
                    print("Empleado no encontrado.")
                    return
                for turno in self.turnos.values():
                    if turno.id_empleado == id_empleado:
                        print(turno, "-", self.clientes[turno.dni_cliente])
            except ValueError:
                print("ID invalido.")
                
        elif opcion == "4":
            try:
                fecha_str = input("Fecha (YYYY-MM-DD): ")
                fecha = datetime.datetime.strptime(fecha_str, "%Y-%m-%d").date()
                for turno in self.turnos.values():
                    if turno.fecha == fecha:
                        print(turno, "-", self.clientes[turno.dni_cliente], "-", self.empleados[turno.id_empleado])
            except ValueError:
                print("Formato de fecha invalido.")
        else:
            print("Opcion invalida.")

#Modificar o cancelar turno
    def modificar_cancelar_turno(self):
        print("\n--- MODIFICAR/CANCELAR TURNO ---")
        try:
            id_turno = int(input("ID del turno: "))
            if id_turno not in self.turnos:
                print("Turno no encontrado.")
                return
        except ValueError:
            print("ID invalido.")
            return
        
        turno = self.turnos[id_turno]
        print(f"Turno actual: {turno}")
        print("1. Modificar")
        print("2. Cancelar")
        opcion = input("Seleccione una opcion: ")
        
        if opcion == "1":
            try:
                nueva_fecha = input(f"Nueva fecha [{turno.fecha}]: ") or str(turno.fecha)
                nueva_fecha = datetime.datetime.strptime(nueva_fecha, "%Y-%m-%d").date()
                
                nueva_hora = input(f"Nueva hora [{turno.hora}]: ") or str(turno.hora)
                nueva_hora = datetime.datetime.strptime(nueva_hora, "%H:%M").time()
                
                #Mostrar empleados disponibles
                print("\nEmpleados disponibles:")
                for emp in self.empleados.values():
                    print(f"{emp.id_empleado}. {emp.nombre} - {emp.especialidad}")
                
                nuevo_id_empleado = int(input(f"ID del empleado [{turno.id_empleado}]: ") or str(turno.id_empleado))
                if nuevo_id_empleado not in self.empleados:
                    print("Empleado no existe.")
                    return
                
                #Validar disponibilidad
                for t in self.turnos.values():
                    if (t.id_turno != id_turno and 
                        t.id_empleado == nuevo_id_empleado and 
                        t.fecha == nueva_fecha and 
                        t.hora == nueva_hora):
                        print("Horario no disponible.")
                        return
                
                #Actualizar atributos del turno
                turno.fecha = nueva_fecha
                turno.hora = nueva_hora
                turno.id_empleado = nuevo_id_empleado
                turno.servicio = input(f"Nuevo servicio [{turno.servicio}]: ") or turno.servicio
                
                self.guardar_datos()
                print("Turno modificado")
            except ValueError:
                print("Formato de fecha/hora invalido.")
        elif opcion == "2":
            del self.turnos[id_turno]
            self.guardar_datos()
            print("Turno cancelado")
        else:
            print("Opcion invalida.")