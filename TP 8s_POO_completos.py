#Alumno José Eduardo Flores

# Ejercicio 1 - Clase Rectángulo

class Rectangulo:
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    def area(self):
        return self.base * self.altura


# Ejercicio 2 

class Mate:
    def __init__(self, n):
        self.n = n
        self.cebadas_restantes = n
        self.lleno = False

    def cebar(self):
        if self.lleno:
            raise Exception("¡Cuidado! ¡Te quemaste!")
        self.lleno = True
        print("Mate cebado correctamente.")

    def beber(self):
        if not self.lleno:
            raise Exception("¡El mate está vacío!")
        self.lleno = False
        if self.cebadas_restantes > 0:
            self.cebadas_restantes -= 1
        else:
            print("Advertencia: el mate está lavado.")
        print("Mate bebido, quedan", self.cebadas_restantes, "cebadas.")


# Ejercicio 3 - 
class Corcho:
    def __init__(self, bodega):
        self.bodega = bodega


class Botella:
    def __init__(self, corcho=None):
        self.corcho = corcho


class Sacacorchos:
    def __init__(self):
        self.corcho = None

    def destapar(self, botella):
        if botella.corcho is None:
            raise Exception("La botella ya está destapada.")
        if self.corcho is not None:
            raise Exception("El sacacorchos ya tiene un corcho.")
        self.corcho = botella.corcho
        botella.corcho = None
        print("Botella destapada correctamente.")

    def limpiar(self):
        if self.corcho is None:
            raise Exception("No hay corcho que limpiar.")
        self.corcho = None
        print("Sacacorchos limpio.")


# Ejercicio 4 

class Restaurante:
    def __init__(self, restaurante_nombre, tipo_comida):
        self.restaurante_nombre = restaurante_nombre
        self.tipo_comida = tipo_comida

    def describir_restaurante(self):
        print(f"Restaurante: {self.restaurante_nombre}, Tipo: {self.tipo_comida}")

    def abrir_restaurante(self):
        print(f"El restaurante {self.restaurante_nombre} está ahora abierto.")


class Heladeria(Restaurante):
    def __init__(self, restaurante_nombre, tipo_comida, sabores):
        super().__init__(restaurante_nombre, tipo_comida)
        self.sabores = sabores

    def mostrar_sabores(self):
        print("Sabores disponibles:")
        for sabor in self.sabores:
            print("-", sabor)


# Ejercicio 5 - 

class Personaje:
    def __init__(self, vida, posicion, velocidad):
        self.vida = vida
        self.posicion = posicion
        self.velocidad = velocidad

    def recibir_ataque(self, danio):
        self.vida -= danio
        if self.vida <= 0:
            raise Exception("El personaje ha muerto.")
        print(f"El personaje tiene {self.vida} de vida restante.")

    def mover(self, direccion):
        self.posicion += self.velocidad * direccion
        print(f"El personaje se movió a la posición {self.posicion}.")


class Soldado(Personaje):
    def __init__(self, vida, posicion, velocidad, ataque):
        super().__init__(vida, posicion, velocidad)
        self.ataque = ataque

    def atacar(self, enemigo):
        enemigo.recibir_ataque(self.ataque)
        print("El soldado atacó causando", self.ataque, "de daño.")


class Campesino(Personaje):
    def __init__(self, vida, posicion, velocidad, cosecha):
        super().__init__(vida, posicion, velocidad)
        self.cosecha = cosecha

    def cosechar(self):
        print(f"El campesino cosechó {self.cosecha} unidades.")
        return self.cosecha


# Ejercicio 6 - Usuario
 
class Usuario:
    def __init__(self, nombre, apellido, edad, email):
        self.nombre = nombre
        self.apellido = apellido
        self.edad = edad
        self.email = email

    def describir_usuario(self):
        print(f"Usuario: {self.nombre} {self.apellido}, Edad: {self.edad}, Email: {self.email}")

    def saludar_usuario(self):
        print(f"Hola {self.nombre}, ¡bienvenido de nuevo!")


# Ejercicio 7 - Admin

class Admin(Usuario):
    def __init__(self, nombre, apellido, edad, email, privilegios):
        super().__init__(nombre, apellido, edad, email)
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        print("Privilegios del administrador:")
        for p in self.privilegios:
            print("-", p)


# ============================
# Ejercicio 8 - Privilegios como clase independiente
# ============================
class Privilegios:
    def __init__(self, privilegios):
        self.privilegios = privilegios

    def mostrar_privilegios(self):
        print("Privilegios:")
        for p in self.privilegios:
            print("-", p)


class AdminConPrivilegios(Usuario):
    def __init__(self, nombre, apellido, edad, email, privilegios):
        super().__init__(nombre, apellido, edad, email)
        self.privilegios = Privilegios(privilegios)


# Ejemplos de prueba 

if __name__ == "__main__":
    rect = Rectangulo(5, 10)
    print("Área del rectángulo:", rect.area())

    mate = Mate(3)
    mate.cebar()
    mate.beber()

    heladeria = Heladeria("Dulce Nieve", "Postres", ["Chocolate", "Vainilla", "Frutilla"])
    heladeria.mostrar_sabores()

    soldado = Soldado(100, 0, 5, 20)
    campesino = Campesino(80, 0, 2, 10)
    try:
        soldado.atacar(campesino)
    except Exception as e:
        print(e)

    admin = Admin("José", "Flores", 35, "admin@correo.com", ["Puede postear en el foro", "Puede borrar post", "Puede banear usuarios"])
    admin.mostrar_privilegios()
