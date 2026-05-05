# 📚 Calculadora de Notas

Aplicación de consola en Python que permite ingresar notas por materia y calcular el promedio final de forma sencilla.

---

## 🚀 Uso

```bash
python calculadora_notas.py
```

Al ejecutarlo, el programa te guiará paso a paso:

```
--- Calculadora de Notas ---
Escribe 'salir' en el nombre de la materia para terminar.

Nombre de la materia: Matemáticas
Nota para Matemáticas: 8.5
Nombre de la materia: Historia
Nota para Historia: 7.0
Nombre de la materia: salir

Tu promedio es: 7.75
```

---

## ⚙️ Cómo funciona

El programa ejecuta la función `pedir_notas()`, que sigue esta lógica:

1. **Solicita materias en bucle** — ingresás el nombre de cada materia una por una.
2. **Registra la nota** — para cada materia, pedirá una nota numérica (acepta decimales).
3. **Finaliza con `salir`** — escribir `salir` como nombre de materia detiene la carga.
4. **Calcula el promedio** — suma todas las notas y las divide entre la cantidad de materias.
5. **Muestra el resultado** — el promedio se imprime con dos decimales.

Si no se ingresó ninguna nota, el programa lo informa y termina sin errores.

---

## ✅ Requisitos

- Python 3.x
- No requiere librerías externas

---

## 🛡️ Manejo de errores

| Situación | Comportamiento |
|---|---|
| Nota no numérica | Muestra un mensaje de error y vuelve a pedir la nota |
| Sin notas ingresadas | Informa que no se registraron datos |

---

## 📁 Estructura del archivo

```
calculadora_notas.py
└── pedir_notas()   # Función principal: entrada, cálculo y salida
```

---

## 📝 Ejemplo de código

```python
def pedir_notas():
    notas = []
    while True:
        materia = input("Nombre de la materia: ")
        if materia.lower() == 'salir':
            break
        try:
            nota = float(input(f"Nota para {materia}: "))
            notas.append(nota)
        except ValueError:
            print("Por favor, ingresa un número válido para la nota.")

    if notas:
        promedio = sum(notas) / len(notas)
        print(f'\nTu promedio es: {promedio:.2f}')
    else:
        print("No se ingresaron notas.")
```

---

## 🤝 Contribuciones

¡Las mejoras son bienvenidas! Algunas ideas:

- Guardar los resultados en un archivo `.txt` o `.csv`
- Agregar ponderaciones por materia
- Agregar una interfaz gráfica con `tkinter`
