#clase que genera el registro de los objetos con los atributos necesarios.

class Registro(object):
    def __init__(self, **kwargs):
        for clave, valor in kwargs.items():
            setattr(self, clave, valor)
    
    def __str__(self):
        atributos = []
        for clave, valor in self.__dict__.items():
            atributos.append(f"{clave}: {valor}")
        clase = self.__class__.__name__
        return f"{clase}({', '.join(atributos)})"

