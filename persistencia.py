import os
from Transformador import transformador
from entidades import Cliente, Empleado, Turno

class DB(object):

    def __init__(self, nombre_archivo, tipo_registro=None):
        self.nombre_archivo = nombre_archivo
        self.tipo_registro = tipo_registro

    def leer_registro(self):

        db = []
        if not os.path.exists(self.nombre_archivo):
            return db
        
        file = open(self.nombre_archivo, "rt")
        line = file.readline()

        if line == "":
            file.close()
            return db
        
        keys = line.strip().split(",")
        trans = transformador(keys, self.tipo_registro)
        line = file.readline()
        while line != "":
            values = line.strip().split(",")
            obj = trans.to_object(values)
            if obj is not None:
                db.append(obj)
            line = file.readline()

        file.close()
        return db

    def guardar_registro(self, registro):
        if not registro:
            return
            
        file = open(self.nombre_archivo, "wt")
        
        # Escribir encabezado
        if registro:
            encabezado = ",".join(registro[0].__dict__.keys()) + "\n"
            file.write(encabezado)
        
        # Escribir registros
        for registro in registro:
            valores = []
            for key in registro.__dict__.keys():
                valores.append(str(getattr(registro, key, "")))
            linea = ",".join(valores) + "\n"
            file.write(linea)
        
        file.close()
# clases abstractas para crear bases de datos
    @classmethod
    def crear_db_clientes(cls, nombre_archivo):
        return cls(nombre_archivo, Cliente)
    
    @classmethod
    def crear_db_empleados(cls, nombre_archivo):
        return cls(nombre_archivo, Empleado)
    
    @classmethod
    def crear_db_turnos(cls, nombre_archivo):
        return cls(nombre_archivo, Turno)