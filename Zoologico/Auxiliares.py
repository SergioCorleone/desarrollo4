from Animal import Animal
class funciones:
    def csv_a_diccionario(self,file_path):
        diccionario = {}
        with open(file_path, 'r') as file:
            for line in file:
                key, value = line.strip().split(',')
                diccionario[key] = value
        return diccionario
    
    def diccionario_a_csv(self,diccionario, file_path):
        with open(file_path, 'w') as file:
            for key, value in diccionario.items():
                file.write(f"{key},{value}\n")

    def listar_animales_por_categoria(self, animales, categoria):
        return [animal for animal in animales if animal.categoria == categoria]
    
    def listar_animales_por_caracteristica(self, animales, caracteristica):
        return [animal for animal in animales if caracteristica in animal.caracteristicas]
    
    def agregar_animal_a_csv(self, animales : Animal, file_path):
        if isinstance(animales, Animal):
            with open(file_path, 'a') as file:
                for animal in animales:
                    file.write(f"{animal.nombre},{animal.categoria},{','.join(animal.caracteristicas)}\n")
        else:
            print("El objeto proporcionado no es una instancia de la clase Animal.")
    
    def crear_animal(self, nombre, categoria, caracteristicas:dict):
        caracteristicas = []
        clases_de_animales = ['Mamífero', 'Ave', 'Reptil', 'Anfibio', 'Pez', 'Insecto']
        nombre = input("Ingrese el nombre del animal: ")
        clase = input("Ingrese la clase del animal:(Mamífero, Ave, Reptil, Anfibio, Pez, Insecto) ")
        if clase in clases_de_animales:
            categoria = clase
        else:
            print("Clase no válida. Por favor, ingrese una clase válida.")
            return None
        print("Las características disponibles son: pelo,plumas,huevos,leche,vuela,acuatico,depredador,dientes,espinazo,respira,venenoso,aletas,patas,cola,domestico,tamanio_gato")
        caracteristicas_input = input("Ingrese las características del animal (separadas por comas): ")
        caracteristicas = [caracteristica.strip() for caracteristica in caracteristicas_input.split(',')]
        return Animal(nombre, categoria, caracteristicas)

    def menu(self):
        print("Bienvenido al Zoológico")
        print("1. Listar animales por categoría")
        print("2. Listar animales por característica")
        print("3. Agregar un nuevo animal")
        print("4. Salir")