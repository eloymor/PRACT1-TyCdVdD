
class Observatorio:
    def __init__(self,
                 nombre: str,
                 id_obs: str,
                 variables: list[str],
                 valores: list[str]
                 ):
        self.nombre = nombre
        self.id_obs = id_obs
        self.variables = variables
        self.valores = valores

    def __len__(self):
        return len(self.variables)
    def __str__(self):
        return f"Observatorio: {self.nombre}"
    def __repr__(self):
        return (f"Observatorio(nombre='{self.nombre}', id_obs='{self.id_obs}',"
                f" variables={self.variables}, valores={self.valores})")

    def get_table(self):
        return {
            "observatorio": [self.nombre] * len(self),
            "id": [self.id_obs] * len(self),
            "variables": self.variables,
            "valores": self.valores
        }
