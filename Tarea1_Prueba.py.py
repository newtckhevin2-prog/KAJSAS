# Tarea 1

# Khevin Flores


# Validar valor

def validarValor(val): # Valida que val NO sea negativo.
    if val <= 0:
        return("Error en el valor. Solo se admiten valores positivos")
    else:
        return("El valor es positivo")
        

# Validar unidad

def validarUnidad(u):

    # Pasamos todo a minúsculas
    unidad = u.lower()

    # Masa
    if unidad == "g" or unidad == "gramo":
        return "Unidad válida de masa"
    elif unidad == "mg" or unidad == "miligramo":
        return "Unidad válida de masa"
    elif unidad == "kg" or unidad == "kilogramo":
        return "Unidad válida de masa"

 # Presión
    
    elif unidad == "mmhg" or unidad == "torr":
        return "Unidad válida de presión"
    elif unidad == "pa" or unidad == "pascal":
        return "Unidad válida de presión"

  
# Caso de error
    
    else:
        return "Unidad insertada no válida."

# Probando validarValor
print(validarValor(21))    # Debería decir que es positivo
print(validarValor(-5))    # Debería dar error
print(validarValor(0))     # Debería dar error

# Probando validarUnidad
print(validarUnidad("g"))       # Unidad válida de masa
print(validarUnidad("Gramo"))   # Unidad válida de masa
print(validarUnidad("kg"))      # Unidad válida de masa
print(validarUnidad("torr"))    # Unidad válida de presión
print(validarUnidad("Pa"))      # Unidad válida de presión
print(validarUnidad("litro"))   # Unidad insertada no válida

# A continuación, pruebas

validarValor(-110)

validarValor(110)

validarUnidad("mg")

validarUnidad("MG")

validarUnidad("mG")

validarUnidad("MMhG")

# Validar unidades

# Nueva funcion validadora
def validarUnidades(u1,u2):
    # Revisamos la primera unidad
    Unidad_1 = validarUnidad(u1)
    # Revisamos la segunda unidad
    Unidad_2 = validarUnidad(u2)

    # Ahora comparamos los resultados
    if "masa" in Unidad_1 and "masa" in Unidad_2:
        return "Las unidades son compatibles (masa con masa)"
    elif "presión" in Unidad_1 and "presión" in Unidad_2:
        return "Las unidades son compatibles (presión con presión)"
    else:
        return "Error: unidades incompatibles"

# Probemos

print(validarUnidades("g", "kg"))      # Compatible (masa)
print(validarUnidades("torr", "pa"))   # Compatible (presión)
print(validarUnidades("g", "pa"))      # Incompatible
print(validarUnidades("mg", "kg"))     # Compatible (masa)
print(validarUnidades("mmhg", "gramo"))# Incompatible

validarUnidades("g", "kg")

validarUnidades("g", "mmhg")

validarUnidades("mmhg", "pa")

validarUnidades("mmhg", "PASCALES")

validarUnidades("mmhg", "PASCAL")

