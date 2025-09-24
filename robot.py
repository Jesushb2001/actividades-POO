# A new class method to represent a generic robot.
class Robot:
    """
    Clase que representa un robot genérico.
    Tiene un nombre y un nivel de batería.
    """
    def __init__(self, nombre, bateria=100):
        # Guardamos el nombre del robot en un atributo
        self.nombre = nombre
        # Guardamos la batería inicial (100 por defecto)
        self.bateria = bateria
        # Estado inicial: apagado
        self.encendido = False

    def encender(self):
        # Solo puede encenderse si hay batería
        if self.bateria > 0:
            self.encendido = True
            print(f"{self.nombre} está encendido.")
        else:
            print(f"{self.nombre} no puede encenderse: batería agotada.")

    def apagar(self):
        # Cambiamos el estado a apagado
        self.encendido = False
        print(f"{self.nombre} se apagó.")

    def describir(self):
        # Devuelve un texto con la información del robot
        estado = "encendido" if self.encendido else "apagado"
        return f"Robot {self.nombre} | Batería: {self.bateria}% | Estado: {estado}"

    def cargar_bateria(self):
        self.bateria = 100
        print(f"{self.nombre} ha cargado su batería al 100%.")

    def reducir_bateria(self, cantidad):
        self.bateria = max(0, self.bateria - cantidad)

    def saludar(self):
        if self.encendido:
            print(f"Hola, soy {self.nombre}.")
        else:
            print(f"{self.nombre} está apagado y no puede saludar.")

# Creamos un objeto (instancia) de la clase Robot
robot1 = Robot("R2D2", bateria=80)

# Usamos sus nuevos métodos
robot1.encender()
robot1.saludar()
robot1.cargar_bateria()
print(robot1.describir())
robot1.apagar()
# Definimos una subclase que hereda de Robot
class RobotMovil(Robot):
    """
    Robot que puede moverse en un plano 2D.
    Hereda de Robot y añade atributos x, y.
    """
    def __init__(self, nombre, bateria=100, x=0, y=0):
        # Llamamos al constructor de la clase base
        super().__init__(nombre, bateria)
        # Añadimos atributos propios
        self.x = x
        self.y = y

    def mover(self, dx, dy):
        # Solo se mueve si está encendido
        if self.encendido and self.bateria > 0:
            self.x += dx
            self.y += dy
            # Cada movimiento consume 10% de la batería
            self.reducir_bateria(10)
            print(f"{self.nombre} se movió a ({self.x}, {self.y}).")
        else:
            print(f"{self.nombre} no puede moverse (apagado o sin batería).")

    # Sobrescribimos el método describir
    def describir(self):
        estado = "encendido" if self.encendido else "apagado"
        return (f"RobotMovil {self.nombre} | Posición: ({self.x}, {self.y}) | "
                f"Batería: {self.bateria}% | Estado: {estado}")

# Creamos un objeto de tipo RobotMovil
robot2 = RobotMovil("Wall-E", bateria=50)

print(robot2.describir())
robot2.encender()
robot2.mover(2, 3)
print(robot2.describir())
robot2.apagar()
# Nueva subclase: Robot de limpieza
class RobotLimpieza(Robot):
    """
    Robot dedicado a la limpieza.
    Añade un estado para la limpieza.
    """
    def __init__(self, nombre, bateria=100):
        super().__init__(nombre, bateria)
        self.limpiando = False

    def limpiar_area(self):
        if self.encendido and self.bateria >= 20:
            self.limpiando = True
            print(f"{self.nombre} está limpiando...")
            self.reducir_bateria(20) # La limpieza consume mucha batería
        else:
            print(f"{self.nombre} no puede limpiar (apagado o sin suficiente batería).")
            self.limpiando = False
    
    # Sobrescribimos el método describir
    def describir(self):
        desc_base = super().describir()
        estado_limpieza = "Limpiando" if self.limpiando else "En espera"
        return f"{desc_base} | Tarea: {estado_limpieza}"

# Creamos un objeto de tipo RobotLimpieza
robot3 = RobotLimpieza("Roomba")
robot3.encender()
robot3.limpiar_area()
print(robot3.describir())
robot3.apagar()
# Nueva subclase: Robot de seguridad
class RobotSeguridad(Robot):
    """
    Robot dedicado a la seguridad.
    Añade un estado de patrulla.
    """
    def __init__(self, nombre, bateria=100):
        super().__init__(nombre, bateria)
        self.patrullando = False

    def patrullar(self):
        if self.encendido and self.bateria >= 5:
            self.patrullando = True
            print(f"{self.nombre} está patrullando el área.")
            self.reducir_bateria(5) # Patrullar consume poca batería
        else:
            print(f"{self.nombre} no puede patrullar (apagado o sin batería).")
            self.patrullando = False

    # Sobrescribimos el método describir
    def describir(self):
        desc_base = super().describir()
        estado_patrulla = "Patrullando" if self.patrullando else "En punto de control"
        return f"{desc_base} | Tarea: {estado_patrulla}"

# Creamos un objeto de tipo RobotSeguridad
robot4 = RobotSeguridad("T-800")
robot4.encender()
robot4.patrullar()
print(robot4.describir())
robot4.apagar()
# Ejemplo de polimorfismo
# Creamos una lista con robots de distintos tipos
print("\n--- Ejemplo de Polimorfismo ---")
robots = [robot1, robot2, robot3, robot4]

# Recorremos la lista y llamamos al mismo método 'describir'
for r in robots:
    print(r.describir())
 # --- COMENTARIOS: DETALLES DE LOS CAMBIOS ---

## Nuevas Funcionalidades
# - Agregué a la clase `Robot` los métodos `cargar_bateria()`, `reducir_bateria(cantidad)` y `saludar()`. 
## Nuevas Subclases
# - `RobotLimpieza`, que **hereda** de `Robot`. Le di un atributo `self.limpiando` y un método `limpiar_area()`. Además, **sobrescribí** el método `describir()` para que muestre su estado de limpieza.
# - `RobotSeguridad`, que también **hereda** de `Robot`. Le añadí un atributo `self.patrullando` y un método `patrullar()`. Su método `describir()` también fue **sobrescrito** para mostrar su estado de patrulla.

## Demostración de Polimorfismo
# - Al final, creé una lista de objetos de los diferentes tipos de robots. Al recorrer la lista y llamar al mismo método `describir()`, cada objeto responde de forma única, lo que demuestra el **polimorfismo**. 
