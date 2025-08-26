def cifrar_cesar(texto, clave):
    """
    Cifra un texto usando el Cifrado César con una clave dada.

    Parámetros:
        texto (str): El texto que se quiere cifrar.
        clave (int): El número de posiciones a mover cada letra.

    Retorna:
        str: El texto cifrado.
    """
    texto_cifrado = ""
    # Se define el alfabeto en mayúsculas
    alfabeto = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    
    # Recorremos cada letra del texto
    for letra in texto.upper():
        # Verificamos que sea una letra del alfabeto
        if letra in alfabeto:
            # Encontramos la posición de la letra
            posicion = alfabeto.find(letra)
            # Calculamos la nueva posición con la clave
            nueva_posicion = (posicion + clave) % 26
            # Agregamos la nueva letra al texto cifrado
            texto_cifrado += alfabeto[nueva_posicion]
        else:
            # Si no es una letra, la agregamos sin cambios
            texto_cifrado += letra
    
    return texto_cifrado

def descifrar_cesar(texto_cifrado, clave):
    """
    Descifra un texto cifrado usando el Cifrado César.
    """
    return cifrar_cesar(texto_cifrado, -clave)

# --- EJEMPLO DE USO ---
texto_original = "Hola Mundo"
clave_secreta = 3

# Ciframos el texto
texto_cifrado = cifrar_cesar(texto_original, clave_secreta)
print(f"Texto Original: {texto_original}")
print(f"Texto Cifrado: {texto_cifrado}")

# Desciframos el texto
texto_descifrado = descifrar_cesar(texto_cifrado, clave_secreta)
print(f"Texto Descifrado: {texto_descifrado}")