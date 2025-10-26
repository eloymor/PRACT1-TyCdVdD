
class Observatorio:
    def __init__(self,
                 nombre: str,
                 variables: list[str],
                 valores: list[str]
                 ):
        self.nombre = nombre
        self.variables = variables
        self.valores = valores

    def __len__(self):
        return len(self.variables)
    def __str__(self):
        return f"Observatorio: {self.nombre}"
    def __repr__(self):
        return f"Observatorio(nombre='{self.nombre}', variables={self.variables}, valores={self.valores})"

    def get_table(self):
        return {
            "observatorio": [self.nombre] * len(self),
            "variables": self.variables,
            "valores": self.valores
        }
