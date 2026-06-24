# -*- coding: utf-8 -*-

"""
PROYECTO LOGICA: Katas de Python
Archivo con la resolucion de los ejercicios propuestos.
"""

from functools import reduce
import math
import re


# Ejercicio 1. Escribe una funcion que reciba una cadena de texto como parametro
# y devuelva un diccionario con las frecuencias de cada letra en la cadena.
# Los espacios no deben ser considerados.
def frecuencias_letras(cadena):
    frecuencias = {}
    for caracter in cadena.lower():
        if caracter != " ":
            frecuencias[caracter] = frecuencias.get(caracter, 0) + 1
    return frecuencias


# Ejercicio 2. Dada una lista de numeros, obten una nueva lista con el doble
# de cada valor. Usa la funcion map().
def doblar_valores(numeros):
    return list(map(lambda numero: numero * 2, numeros))


# Ejercicio 3. Escribe una funcion que tome una lista de palabras y una palabra
# objetivo como parametros. La funcion debe devolver una lista con todas las
# palabras de la lista original que contengan la palabra objetivo.
def buscar_palabras(lista_palabras, palabra_objetivo):
    return [
        palabra
        for palabra in lista_palabras
        if palabra_objetivo.lower() in palabra.lower()
    ]


# Ejercicio 4. Genera una funcion que calcule la diferencia entre los valores
# de dos listas. Usa la funcion map().
def diferencia_listas(lista_1, lista_2):
    return list(map(lambda valor_1, valor_2: valor_1 - valor_2, lista_1, lista_2))


# Ejercicio 5. Escribe una funcion que tome una lista de numeros como parametro
# y un valor opcional nota_aprobado, que por defecto es 5. La funcion debe
# calcular la media de los numeros en la lista y determinar si la media es mayor
# o igual que nota_aprobado. Si es asi, el estado sera "aprobado", de lo
# contrario, sera "suspenso". La funcion debe devolver una tupla que contenga
# la media y el estado.
def evaluar_media(numeros, nota_aprobado=5):
    if len(numeros) == 0:
        raise ValueError("La lista de notas no puede estar vacia")

    media = sum(numeros) / len(numeros)
    estado = "aprobado" if media >= nota_aprobado else "suspenso"
    return media, estado


# Ejercicio 6. Escribe una funcion que calcule el factorial de un numero de
# manera recursiva.
def factorial_recursivo(numero):
    if numero < 0:
        raise ValueError("El factorial no esta definido para numeros negativos")
    if numero == 0 or numero == 1:
        return 1
    return numero * factorial_recursivo(numero - 1)


# Ejercicio 7. Genera una funcion que convierta una lista de tuplas a una lista
# de strings. Usa la funcion map().
def tuplas_a_strings(lista_tuplas):
    return list(map(lambda tupla: " ".join(map(str, tupla)), lista_tuplas))


# Ejercicio 8. Escribe un programa que pida al usuario dos numeros e intente
# dividirlos. Si el usuario ingresa un valor no numerico o intenta dividir por
# cero, maneja esas excepciones de manera adecuada. Asegurate de mostrar un
# mensaje indicando si la division fue exitosa o no.
def dividir_dos_numeros():
    try:
        numero_1 = float(input("Introduce el primer numero: "))
        numero_2 = float(input("Introduce el segundo numero: "))
        resultado = numero_1 / numero_2
        print(f"Division realizada correctamente. Resultado: {resultado}")
        return resultado
    except ValueError:
        print("Error: se debe introducir un valor numerico.")
    except ZeroDivisionError:
        print("Error: no se puede dividir entre cero.")

    print("La division no se ha podido realizar.")
    return None


# Ejercicio 9. Escribe una funcion que tome una lista de nombres de mascotas
# como parametro y devuelva una nueva lista excluyendo ciertas mascotas
# prohibidas en Espana. La lista de mascotas a excluir es ["Mapache", "Tigre",
# "Serpiente Piton", "Cocodrilo", "Oso"]. Usa la funcion filter().
def filtrar_mascotas(mascotas):
    mascotas_prohibidas = ["mapache", "tigre", "serpiente piton", "serpiente pitón", "cocodrilo", "oso"]
    return list(
        filter(lambda mascota: mascota.lower() not in mascotas_prohibidas, mascotas)
    )


# Ejercicio 10. Escribe una funcion que reciba una lista de numeros y calcule
# su promedio. Si la lista esta vacia, lanza una excepcion personalizada y
# maneja el error adecuadamente.
class ListaVaciaError(Exception):
    pass


def calcular_promedio_con_excepcion(numeros):
    if len(numeros) == 0:
        raise ListaVaciaError("No se puede calcular el promedio de una lista vacia")
    return sum(numeros) / len(numeros)


def promedio_controlado(numeros):
    try:
        promedio = calcular_promedio_con_excepcion(numeros)
        print(f"El promedio es: {promedio}")
        return promedio
    except ListaVaciaError as error:
        print(f"Error: {error}")
        return None


# Ejercicio 11. Escribe un programa que pida al usuario que introduzca su edad.
# Si el usuario ingresa un valor no numerico o un valor fuera del rango esperado
# (por ejemplo, menor que 0 o mayor que 120), maneja las excepciones
# adecuadamente.
def pedir_edad():
    try:
        edad = int(input("Introduce tu edad: "))
        if edad < 0 or edad > 120:
            raise ValueError("La edad debe estar entre 0 y 120")
        print(f"Edad introducida correctamente: {edad}")
        return edad
    except ValueError as error:
        print(f"Error: {error}")
        return None


# Ejercicio 12. Genera una funcion que al recibir una frase devuelva una lista
# con la longitud de cada palabra. Usa la funcion map().
def longitud_palabras(frase):
    palabras = frase.split()
    return list(map(len, palabras))


# Ejercicio 13. Genera una funcion la cual, para un conjunto de caracteres,
# devuelva una lista de tuplas con cada letra en mayusculas y minusculas. Las
# letras no pueden estar repetidas. Usa la funcion map().
def mayusculas_minusculas(caracteres):
    caracteres_unicos = list(dict.fromkeys(caracteres))
    return list(map(lambda letra: (letra.upper(), letra.lower()), caracteres_unicos))


# Ejercicio 14. Crea una funcion que retorne las palabras de una lista de
# palabras que comience con una letra en especifico. Usa la funcion filter().
def palabras_por_inicial(palabras, letra):
    return list(filter(lambda palabra: palabra.lower().startswith(letra.lower()), palabras))


# Ejercicio 15. Crea una funcion lambda que sume 3 a cada numero de una lista dada.
sumar_tres = lambda numeros: list(map(lambda numero: numero + 3, numeros))


# Ejercicio 16. Escribe una funcion que tome una cadena de texto y un numero
# entero n como parametros y devuelva una lista de todas las palabras que sean
# mas largas que n. Usa la funcion filter().
def palabras_mas_largas(texto, n):
    palabras = texto.split()
    return list(filter(lambda palabra: len(palabra) > n, palabras))


# Ejercicio 17. Crea una funcion que tome una lista de digitos y devuelva el
# numero correspondiente. Por ejemplo, [5, 7, 2] corresponde al numero 572.
# Usa la funcion reduce().
def digitos_a_numero(digitos):
    return reduce(lambda acumulado, digito: acumulado * 10 + digito, digitos, 0)


# Ejercicio 18. Escribe un programa en Python que cree una lista de diccionarios
# que contenga informacion de estudiantes (nombre, edad, calificacion) y use la
# funcion filter para extraer a los estudiantes con una calificacion mayor o
# igual a 90. Usa la funcion filter().
estudiantes = [
    {"nombre": "Laura", "edad": 23, "calificacion": 92},
    {"nombre": "Carlos", "edad": 25, "calificacion": 84},
    {"nombre": "Marta", "edad": 22, "calificacion": 96},
    {"nombre": "Javier", "edad": 24, "calificacion": 89},
]


def estudiantes_con_calificacion_alta(lista_estudiantes):
    return list(
        filter(lambda estudiante: estudiante["calificacion"] >= 90, lista_estudiantes)
    )


# Ejercicio 19. Crea una funcion lambda que filtre los numeros impares de una
# lista dada.
filtrar_impares = lambda numeros: list(filter(lambda numero: numero % 2 != 0, numeros))


# Ejercicio 20. Para una lista con elementos tipo integer y string obten una
# nueva lista solo con los valores int. Usa la funcion filter().
def obtener_enteros(lista_mixta):
    return list(filter(lambda elemento: type(elemento) == int, lista_mixta))


# Ejercicio 21. Crea una funcion que calcule el cubo de un numero dado mediante
# una funcion lambda.
cubo = lambda numero: numero ** 3


# Ejercicio 22. Dada una lista numerica, obten el producto total de los valores
# de dicha lista. Usa la funcion reduce().
def producto_total(numeros):
    return reduce(lambda acumulado, numero: acumulado * numero, numeros, 1)


# Ejercicio 23. Concatena una lista de palabras. Usa la funcion reduce().
def concatenar_palabras(palabras):
    return reduce(
        lambda acumulado, palabra: acumulado + " " + palabra if acumulado else palabra,
        palabras,
        "",
    )


# Ejercicio 24. Calcula la diferencia total en los valores de una lista. Usa la
# funcion reduce().
def diferencia_total(numeros):
    if len(numeros) == 0:
        raise ValueError("La lista no puede estar vacia")
    return reduce(lambda acumulado, numero: acumulado - numero, numeros)


# Ejercicio 25. Crea una funcion que cuente el numero de caracteres en una
# cadena de texto dada.
def contar_caracteres(cadena):
    return len(cadena)


# Ejercicio 26. Crea una funcion lambda que calcule el resto de la division
# entre dos numeros dados.
resto_division = lambda dividendo, divisor: dividendo % divisor


# Ejercicio 27. Crea una funcion que calcule el promedio de una lista de numeros.
def calcular_promedio(numeros):
    if len(numeros) == 0:
        raise ValueError("La lista no puede estar vacia")
    return sum(numeros) / len(numeros)


# Ejercicio 28. Crea una funcion que busque y devuelva el primer elemento
# duplicado en una lista dada.
def primer_duplicado(lista):
    elementos_vistos = set()
    for elemento in lista:
        if elemento in elementos_vistos:
            return elemento
        elementos_vistos.add(elemento)
    return None


# Ejercicio 29. Crea una funcion que convierta una variable en una cadena de
# texto y enmascare todos los caracteres con el caracter '#', excepto los
# ultimos cuatro.
def enmascarar_variable(variable):
    texto = str(variable)
    if len(texto) <= 4:
        return texto
    return "#" * (len(texto) - 4) + texto[-4:]


# Ejercicio 30. Crea una funcion que determine si dos palabras son anagramas,
# es decir, si estan formadas por las mismas letras pero en diferente orden.
def son_anagramas(palabra_1, palabra_2):
    palabra_1_limpia = palabra_1.replace(" ", "").lower()
    palabra_2_limpia = palabra_2.replace(" ", "").lower()

    return (
        sorted(palabra_1_limpia) == sorted(palabra_2_limpia)
        and palabra_1_limpia != palabra_2_limpia
    )


# Ejercicio 31. Crea una funcion que solicite al usuario ingresar una lista de
# nombres y luego solicite un nombre para buscar en esa lista. Si el nombre esta
# en la lista, se imprime un mensaje indicando que fue encontrado, de lo
# contrario, se lanza una excepcion.
class NombreNoEncontradoError(Exception):
    pass


def buscar_nombre_interactivo():
    nombres_texto = input("Introduce una lista de nombres separados por comas: ")
    nombres = [nombre.strip() for nombre in nombres_texto.split(",")]
    nombre_buscado = input("Introduce el nombre a buscar: ").strip()

    if nombre_buscado in nombres:
        print(f"El nombre {nombre_buscado} fue encontrado.")
        return True

    raise NombreNoEncontradoError(f"El nombre {nombre_buscado} no esta en la lista")


# Ejercicio 32. Crea una funcion que tome un nombre completo y una lista de
# empleados, busque el nombre completo en la lista y devuelve el puesto del
# empleado si esta en la lista, de lo contrario, devuelve un mensaje indicando
# que la persona no trabaja aqui.
def obtener_puesto_empleado(nombre_completo, empleados):
    for empleado in empleados:
        if empleado["nombre_completo"].lower() == nombre_completo.lower():
            return empleado["puesto"]
    return "La persona no trabaja aqui"


# Ejercicio 33. Crea una funcion lambda que sume elementos correspondientes de
# dos listas dadas.
sumar_listas = lambda lista_1, lista_2: list(
    map(lambda valor_1, valor_2: valor_1 + valor_2, lista_1, lista_2)
)


# Ejercicio 34. Crea la clase Arbol, define un arbol generico con un tronco y
# ramas como atributos. Los metodos disponibles son: crecer_tronco, nueva_rama,
# crecer_ramas, quitar_rama e info_arbol. El objetivo es implementar estos
# metodos para manipular la estructura del arbol.
class Arbol:
    def __init__(self):
        self.tronco = 1
        self.ramas = []

    def crecer_tronco(self):
        self.tronco += 1

    def nueva_rama(self):
        self.ramas.append(1)

    def crecer_ramas(self):
        self.ramas = [rama + 1 for rama in self.ramas]

    def quitar_rama(self, posicion):
        if posicion < 0 or posicion >= len(self.ramas):
            raise IndexError("La posicion indicada no existe")
        self.ramas.pop(posicion)

    def info_arbol(self):
        return {
            "longitud_tronco": self.tronco,
            "numero_ramas": len(self.ramas),
            "longitudes_ramas": self.ramas,
        }


# Caso de uso del ejercicio 34.
def caso_uso_arbol():
    arbol = Arbol()
    arbol.crecer_tronco()
    arbol.nueva_rama()
    arbol.crecer_ramas()
    arbol.nueva_rama()
    arbol.nueva_rama()
    arbol.quitar_rama(2)
    return arbol.info_arbol()


# Ejercicio 35. No aparece en el PDF facilitado. Se deja indicado para no
# inventar un enunciado que no esta incluido en el documento original.


# Ejercicio 36. Crea la clase UsuarioBanco, representa a un usuario de un banco
# con su nombre, saldo y si tiene o no cuenta corriente. Proporciona metodos
# para realizar operaciones como retirar dinero, transferir dinero desde otro
# usuario y agregar dinero al saldo.
class UsuarioBanco:
    def __init__(self, nombre, saldo, cuenta_corriente):
        self.nombre = nombre
        self.saldo = saldo
        self.cuenta_corriente = cuenta_corriente

    def retirar_dinero(self, cantidad):
        if not self.cuenta_corriente:
            raise ValueError("El usuario no tiene cuenta corriente")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero")
        if cantidad > self.saldo:
            raise ValueError("Saldo insuficiente")

        self.saldo -= cantidad
        return self.saldo

    def transferir_dinero(self, otro_usuario, cantidad):
        if not self.cuenta_corriente or not otro_usuario.cuenta_corriente:
            raise ValueError("Ambos usuarios deben tener cuenta corriente")
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero")
        if cantidad > otro_usuario.saldo:
            raise ValueError("El usuario de origen no tiene saldo suficiente")

        otro_usuario.saldo -= cantidad
        self.saldo += cantidad
        return self.saldo

    def agregar_dinero(self, cantidad):
        if cantidad <= 0:
            raise ValueError("La cantidad debe ser mayor que cero")
        self.saldo += cantidad
        return self.saldo


# Caso de uso del ejercicio 36.
def caso_uso_usuario_banco():
    alicia = UsuarioBanco("Alicia", 100, True)
    bob = UsuarioBanco("Bob", 50, True)

    bob.agregar_dinero(20)

    try:
        alicia.transferir_dinero(bob, 80)
    except ValueError as error:
        print(f"No se pudo realizar la transferencia: {error}")

    alicia.retirar_dinero(50)

    return {
        "Alicia": alicia.saldo,
        "Bob": bob.saldo,
    }


# Ejercicio 37. Crea una funcion llamada procesar_texto que procesa un texto
# segun la opcion especificada: contar_palabras, reemplazar_palabras,
# eliminar_palabra. Estas opciones son otras funciones que tenemos que definir
# primero y llamar dentro de la funcion procesar_texto.
def contar_palabras(texto):
    palabras = re.findall(r"\b\w+\b", texto.lower())
    conteo = {}
    for palabra in palabras:
        conteo[palabra] = conteo.get(palabra, 0) + 1
    return conteo


def reemplazar_palabras(texto, palabra_original, palabra_nueva):
    return texto.replace(palabra_original, palabra_nueva)


def eliminar_palabra(texto, palabra_a_eliminar):
    palabras = texto.split()
    palabras_filtradas = [
        palabra for palabra in palabras if palabra.lower() != palabra_a_eliminar.lower()
    ]
    return " ".join(palabras_filtradas)


def procesar_texto(texto, opcion, *args):
    if opcion == "contar":
        return contar_palabras(texto)
    elif opcion == "reemplazar":
        if len(args) != 2:
            raise ValueError("Para reemplazar se necesitan dos argumentos")
        return reemplazar_palabras(texto, args[0], args[1])
    elif opcion == "eliminar":
        if len(args) != 1:
            raise ValueError("Para eliminar se necesita una palabra")
        return eliminar_palabra(texto, args[0])
    else:
        raise ValueError("Opcion no valida")


# Caso de uso del ejercicio 37.
def caso_uso_procesar_texto():
    texto = "Python es util para analizar datos y Python tambien sirve para automatizar tareas"
    return {
        "contar": procesar_texto(texto, "contar"),
        "reemplazar": procesar_texto(texto, "reemplazar", "Python", "R"),
        "eliminar": procesar_texto(texto, "eliminar", "para"),
    }


# Ejercicio 38. Genera un programa que nos diga si es de noche, de dia o tarde
# segun la hora proporcionada por el usuario.
def clasificar_momento_dia(hora):
    if hora < 0 or hora > 23:
        raise ValueError("La hora debe estar entre 0 y 23")

    if hora >= 21 or hora < 6:
        return "noche"
    elif hora >= 6 and hora < 14:
        return "dia"
    else:
        return "tarde"


def programa_momento_dia():
    try:
        hora = int(input("Introduce la hora en formato 0-23: "))
        momento = clasificar_momento_dia(hora)
        print(f"Segun la hora introducida, es de {momento}.")
        return momento
    except ValueError as error:
        print(f"Error: {error}")
        return None


# Ejercicio 39. Escribe un programa que determine que calificacion en texto
# tiene un alumno en base a su calificacion numerica. Las reglas son:
# 0-69 insuficiente, 70-79 bien, 80-89 muy bien, 90-100 excelente.
def calificacion_en_texto(nota):
    if nota < 0 or nota > 100:
        raise ValueError("La nota debe estar entre 0 y 100")

    if nota <= 69:
        return "insuficiente"
    elif nota <= 79:
        return "bien"
    elif nota <= 89:
        return "muy bien"
    else:
        return "excelente"


def programa_calificacion():
    try:
        nota = float(input("Introduce la calificacion numerica: "))
        resultado = calificacion_en_texto(nota)
        print(f"La calificacion es: {resultado}")
        return resultado
    except ValueError as error:
        print(f"Error: {error}")
        return None


# Ejercicio 40. Escribe una funcion que tome dos parametros: figura (una cadena
# que puede ser "rectangulo", "circulo" o "triangulo") y datos (una tupla con
# los datos necesarios para calcular el area de la figura).
def calcular_area(figura, datos):
    figura = figura.lower()

    if figura == "rectangulo":
        base, altura = datos
        return base * altura
    elif figura == "circulo":
        radio = datos[0]
        return math.pi * radio ** 2
    elif figura == "triangulo":
        base, altura = datos
        return (base * altura) / 2
    else:
        raise ValueError("Figura no valida")


# Ejercicio 41. Escribe un programa que utilice condicionales para determinar
# el monto final de una compra en una tienda en linea, despues de aplicar un
# descuento. Debe solicitar precio original, preguntar si hay cupon, pedir el
# valor del cupon si corresponde, validar el descuento y mostrar el precio final.
def calcular_precio_final(precio_original, tiene_cupon, valor_cupon=0):
    if precio_original < 0:
        raise ValueError("El precio original no puede ser negativo")

    if tiene_cupon == "si":
        if valor_cupon > 0:
            return max(precio_original - valor_cupon, 0)
        else:
            return precio_original
    elif tiene_cupon == "no":
        return precio_original
    else:
        raise ValueError("La respuesta sobre el cupon debe ser 'si' o 'no'")


def programa_compra_online():
    try:
        precio_original = float(input("Introduce el precio original del articulo: "))
        tiene_cupon = input("Tienes cupon de descuento? Responde si o no: ").lower()

        if tiene_cupon == "si":
            valor_cupon = float(input("Introduce el valor del cupon: "))
            precio_final = calcular_precio_final(precio_original, tiene_cupon, valor_cupon)
        elif tiene_cupon == "no":
            precio_final = calcular_precio_final(precio_original, tiene_cupon)
        else:
            raise ValueError("La respuesta debe ser si o no")

        print(f"El precio final de la compra es: {precio_final}")
        return precio_final
    except ValueError as error:
        print(f"Error: {error}")
        return None


if __name__ == "__main__":
    print("Archivo de ejercicios cargado correctamente.")
    print("Ejemplo ejercicio 1:", frecuencias_letras("Data Analytics"))
    print("Ejemplo ejercicio 34:", caso_uso_arbol())
    print("Ejemplo ejercicio 37:", caso_uso_procesar_texto())
