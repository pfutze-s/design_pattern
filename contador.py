class ContadorVisitas:
    _instancia = None

    def __init__(self):
        self.contagem = 0
        
    @classmethod
    def get(cls):
        if cls._instancia is None:
            cls._instancia = cls()
        return cls._instancia
    
    def visita(self):
        self.contagem += 1

    def total(self):
        return self.contagem
    
# Testando
a = ContadorVisitas.get()
b = ContadorVisitas.get()

a.visita()
b.visita()

print(a is b)
print(a.total())