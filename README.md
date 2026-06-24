# Proyecto Lógica: Katas de Python

## Descripción del proyecto

Este proyecto recoge la resolución de una serie de ejercicios de lógica de programación en Python. Los ejercicios trabajan conceptos básicos e intermedios del lenguaje, como funciones, estructuras de datos, funciones lambda, `map`, `filter`, `reduce`, control de excepciones, clases y estructuras condicionales.

El objetivo principal es construir un archivo Python ordenado y reutilizable, en el que cada ejercicio quede resuelto de forma independiente y con una estructura clara. La entrega se ha organizado para que el código pueda revisarse fácilmente y para que cada bloque esté encabezado por el enunciado correspondiente.

## Objetivos

- Resolver todos los ejercicios incluidos en el enunciado.
- Aplicar funciones propias, funciones lambda y herramientas funcionales como `map`, `filter` y `reduce`.
- Practicar el tratamiento de errores mediante excepciones estándar y excepciones personalizadas.
- Implementar clases sencillas con atributos y métodos.
- Mantener una estructura de código clara, legible y fácil de revisar.
- Relacionar los ejercicios de programación con operaciones habituales en análisis de datos, como filtrado, transformación, agregación y validación.

## Estructura del repositorio

```text
.
├── katas_python.py
└── README.md
```

### `katas_python.py`

Archivo principal del proyecto. Contiene la resolución de los ejercicios propuestos. Cada ejercicio está separado por comentarios y encabezado con su enunciado.

En el documento original no aparece el ejercicio 35. El enunciado salta directamente del ejercicio 34 al ejercicio 36, por lo que se ha dejado indicado en el archivo `.py` para mantener la numeración y evitar añadir un ejercicio que no forma parte del documento entregado.

### `README.md`

Documento explicativo del proyecto. Resume el objetivo, la estructura, los pasos seguidos y las principales técnicas utilizadas.

## Tecnologías utilizadas

- Python 3
- Funciones propias
- Funciones lambda
- `map()`
- `filter()`
- `reduce()` desde `functools`
- Excepciones personalizadas
- Programación orientada a objetos
- Estructuras condicionales

## Pasos seguidos durante el proyecto

### 1. Organización del archivo Python

Se creó un único archivo `katas_python.py` con los ejercicios ordenados de forma correlativa. Cada bloque incluye un comentario inicial con el enunciado del ejercicio para facilitar la revisión.

La mayor parte de los ejercicios se resolvieron mediante funciones independientes, de forma que puedan probarse por separado sin depender del resto del archivo.

### 2. Resolución de ejercicios de transformación

Los primeros ejercicios se centran en transformar datos de entrada, como cadenas de texto, listas de números, listas de palabras y listas de tuplas. En esta parte se utilizaron operaciones como:

- Conteo de frecuencias.
- Duplicación de valores numéricos.
- Búsqueda de palabras dentro de listas.
- Cálculo de diferencias entre listas.
- Conversión de tuplas a cadenas de texto.

Estas operaciones tienen una relación directa con tareas frecuentes en análisis de datos, especialmente en procesos de limpieza, transformación y preparación de variables.

### 3. Uso de `map`, `filter` y `reduce`

Una parte importante del proyecto consistió en utilizar herramientas de programación funcional:

- `map()` para aplicar una transformación a todos los elementos de una lista.
- `filter()` para seleccionar elementos que cumplen una condición.
- `reduce()` para acumular valores y obtener un resultado final.

Estas funciones son útiles para entender la lógica que hay detrás de muchas operaciones de tratamiento de datos, aunque en proyectos de análisis más grandes puedan utilizarse librerías como pandas.

### 4. Programación orientada a objetos

Se implementaron dos clases:

- `Arbol`, con métodos para modificar el tronco y las ramas.
- `UsuarioBanco`, con métodos para retirar dinero, agregar saldo y transferir dinero desde otro usuario.

Estos ejercicios permiten practicar la organización del código mediante objetos, atributos y métodos. También ayudan a representar entidades con estado propio y operaciones asociadas.

### 5. Ejercicios con condicionales

Los últimos ejercicios trabajan estructuras `if`, `elif` y `else`. Se aplicaron para resolver problemas como:

- Clasificar una hora del día.
- Convertir una nota numérica en una calificación textual.
- Calcular áreas de distintas figuras.
- Aplicar descuentos en una compra online.

Estas estructuras son importantes porque permiten tomar decisiones dentro de un programa en función de los datos disponibles.

## Cómo ejecutar el proyecto

Para ejecutar el archivo principal desde la terminal:

```bash
python katas_python.py
```

El archivo incluye ejemplos básicos dentro del bloque:

```python
if __name__ == "__main__":
```

Estos ejemplos permiten comprobar que el archivo se carga correctamente sin ejecutar automáticamente los ejercicios que requieren introducir datos por teclado.

Las funciones interactivas, como las de división, edad, búsqueda de nombres, momento del día o compra online, pueden ejecutarse manualmente llamándolas desde Python.

Ejemplo:

```python
from katas_python import dividir_dos_numeros

dividir_dos_numeros()
```

## Principales aprendizajes

El proyecto permite practicar la lógica básica de Python, pero también conceptos que son importantes en un contexto de análisis de datos. Muchas de las funciones desarrolladas tienen equivalencia con tareas habituales en un flujo analítico:

- Contar frecuencias en texto.
- Filtrar registros por condiciones.
- Transformar listas de valores.
- Agregar información para obtener métricas finales.
- Validar entradas antes de operar con ellas.
- Manejar errores para evitar resultados inconsistentes.

## Conclusión

La entrega no se limita a resolver ejercicios aislados de sintaxis. El conjunto de funciones permite reforzar una forma de pensar orientada al dato: recibir información de entrada, limpiarla, transformarla, filtrarla, agregarla y devolver un resultado interpretable.

Esta lógica es la base de procesos más avanzados de Data Analytics, donde antes de construir modelos, cuadros de mando o análisis estadísticos es necesario asegurar que los datos se procesan de forma ordenada, reproducible y controlada. Por tanto, los ejercicios sirven como una primera capa práctica para desarrollar criterio analítico y mejorar la calidad del tratamiento de la información.
