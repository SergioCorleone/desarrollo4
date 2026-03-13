"""Clase principal del zoologico, donde se gestionan los animales y se interactúa con el usuario."""

from Animal import Animal
from Auxiliares import funciones

funcionalidades = funciones()

if __name__ == "__main__":

    seleccion = input(funcionalidades.menu())
    while seleccion != '4':
        if seleccion == '1':
            animales = funcionalidades.csv_a_diccionario('zoo.csv')
            categoria = input("Ingrese la categoría de animales que desea listar: ")
            animales_en_categoria = funcionalidades.listar_animales_por_categoria(animales, categoria)
            for animal in animales_en_categoria:
                print(animal)
        elif seleccion == '2':
            caracteristica = input("Ingrese la característica que desea buscar: ")
            animales_con_caracteristica = funcionalidades.listar_animales_por_caracteristica(animales, caracteristica)
            for animal in animales_con_caracteristica:
                print(animal)
        elif seleccion == '3':
            nombre = input("Ingrese el nombre del animal: ")
            categoria = input("Ingrese la categoría del animal: ")
            caracteristicas = input("Ingrese las características del animal (separadas por comas): ").split(',')
            nuevo_animal = Animal(nombre, categoria, caracteristicas)
            funcionalidades.agregar_animal_a_csv(nuevo_animal, 'animales.csv')
        else:
            print("Opción no válida. Por favor, seleccione una opción del menú.")
        
        seleccion = input(funcionalidades.menu())