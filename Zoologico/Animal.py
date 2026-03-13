"""Clase base para representar un animal en el zoológico."""

class Animal:
    def __init__(self, nombre, categoria, caracteristicas):
        self.nombre = nombre
        self.categoria = categoria
        self.caracteristicas = caracteristicas

    def __str__(self):
        return f"{self.nombre} ({self.categoria}): {', '.join(self.caracteristicas)}"