# Definir la función para que :) sea 🙂
def contento(texto):
    # Remplazar :) por el emoji
    texto = texto.replace(":)", "🙂")
    # Devolver el texto
    return texto

def triste(texto):
    texto = texto.replace(":(", "🙁")
    return texto

# Escribir texto original
texto_original = input()

texto_modificado = contento (texto_original)
texto_modificado = triste (texto_modificado)

print(texto_modificado)
