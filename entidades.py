from registro import Registro

# clases de entidades que heredan de Registro
class Cliente(Registro):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

    def validar(self):
        if not hasattr(self, 'nombre') or not self.nombre.strip():
            return False
        
        if hasattr(self, 'dni') and len(self.dni.strip()) != 8:
            return False
        return True
    
    def nombre_completo(self):
        if hasattr(self, 'apellido'):
            return f"{self.nombre} {self.apellido}"
        return self.nombre
    
class Empleado(Registro):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)

class Turno(Registro):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
