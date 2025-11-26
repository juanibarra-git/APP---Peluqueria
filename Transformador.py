from registro import Registro


class transformador(object):
    def __init__(self, atributos, tipo_registro=None):
        self.keys = atributos
        self.tipo_registro = tipo_registro or Registro
    
    def to_dict(self, values):
        if len(values) != len(self.keys):
            return None
        d = {}
        i = 0
        while i < len(self, values):
            d[self.keys[i]] = values[i]
            i = i + 1
        return d
    
    def to_object(self, values):
        if len(values) != len(self.keys):
            return None
        datos = {}
        i = 0
        while i < len(self.keys):
            valor_limpio = values[i].strip()
            datos[self.keys[i].strip()] = valor_limpio
            i = i + 1
        obj = self.tipo_registro(**datos)
        return obj