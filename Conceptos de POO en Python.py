# Definición de la clase base: Animal
# Esta clase representa un animal genérico y demuestra encapsulación con atributos privados.
class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre  # Atributo público: accesible desde fuera de la clase
        self.__edad = edad  # Atributo privado: no se puede acceder directamente desde fuera (encapsulación)

    # Método para obtener la edad privada (getter, parte de la encapsulación)
    def get_edad(self):
        return self.__edad

    # Método para cambiar la edad privada (setter, parte de la encapsulación)
    def set_edad(self, nueva_edad):
        if nueva_edad > 0:  # Validación simple
            self.__edad = nueva_edad
        else:
            print("La edad debe ser positiva.")

    # Método polimórfico: será sobrescrito en clases derivadas
    def hacer_sonido(self):
        return "Sonido genérico de animal"


# Definición de la clase derivada: Perro (hereda de Animal)
# Demuestra herencia: Perro hereda atributos y métodos de Animal, y puede agregar o sobrescribir.
class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)  # Llama al constructor de la clase base (herencia)
        self.raza = raza  # Atributo adicional específico de Perro

    # Sobrescritura del método hacer_sonido (polimorfismo): comportamiento diferente al de la clase base
    def hacer_sonido(self):
        return "Guau guau"


# Creación de instancias (objetos) y demostración de funcionalidad
if __name__ == "__main__":
    # Instancia de la clase base Animal
    animal_generico = Animal("Animalito", 5)
    print(f"Nombre del animal: {animal_generico.nombre}")  # Acceso a atributo público
    print(f"Edad del animal: {animal_generico.get_edad()}")  # Uso de getter para atributo privado
    print(f"Sonido del animal: {animal_generico.hacer_sonido()}")  # Método polimórfico

    # Instancia de la clase derivada Perro
    mi_perro = Perro("Firulais", 3, "Labrador")
    print(f"\nNombre del perro: {mi_perro.nombre}")  # Heredado de Animal
    print(f"Edad del perro: {mi_perro.get_edad()}")  # Heredado de Animal
    print(f"Raza del perro: {mi_perro.raza}")  # Específico de Perro
    print(f"Sonido del perro: {mi_perro.hacer_sonido()}")  # Sobrescrito (polimorfismo)

    # Demostración de encapsulación: intentar cambiar edad directamente falla
    # mi_perro.__edad = 10  # Esto no funcionaría porque es privado
    mi_perro.set_edad(4)  # Usamos el setter
    print(f"Nueva edad del perro: {mi_perro.get_edad()}")