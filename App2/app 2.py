import tkinter as tk
import random

# ==== FUNCIONES PARA CADA GRAMÁTICA ====
def generar_contraseña():
    letras = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    numeros = "0123456789"
    simbolos = "!@#"
    return random.choice(letras) + random.choice(letras) + random.choice(numeros) + random.choice(simbolos)

def generar_correo():
    nombres = ["juan", "maria", "ana", "luis", "sofia", "carlos"]
    dominios = ["gmail", "outlook", "yahoo", "empresa", "proton"]
    extensiones = ["com", "net", "org"]
    return f"{random.choice(nombres)}{random.randint(1,99)}@{random.choice(dominios)}.{random.choice(extensiones)}"

def generar_direccion():
    calles = ["Calle", "Av.", "Boulevard", "Prolongación"]
    nombres = ["Juárez", "Reforma", "Hidalgo", "Morelos", "Independencia"]
    numero = random.randint(1, 999)
    return f"{random.choice(calles)} {random.choice(nombres)} {numero}"

def generar_usuario():
    nombres = ["user", "juan", "ana", "dev", "root", "guest"]
    sufijos = [str(random.randint(10,99)), "_", "_01", "_x"]
    return random.choice(nombres) + random.choice(sufijos)

def generar_codigo():
    letras = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    return f"{random.choice(letras)}{random.choice(letras)}-{random.randint(100,999)}"


# ==== DICCIONARIO DE GRAMÁTICAS ====
gramaticas = {
    "Contraseña": generar_contraseña,
    "Correo electrónico": generar_correo,
    "Dirección": generar_direccion,
    "Usuario": generar_usuario,
    "Código de producto": generar_codigo
}


# ==== CREAR VENTANA PRINCIPAL ====
ventana = tk.Tk()
ventana.title("Generador de palabras por gramáticas")
ventana.geometry("480x400")
ventana.config(bg="#1e1e1e")

# ==== FRAME MENÚ PRINCIPAL ====
frame_menu = tk.Frame(ventana, bg="#1e1e1e")
frame_menu.pack(fill="both", expand=True)

titulo = tk.Label(
    frame_menu,
    text="Selecciona una gramática:",
    font=("Arial", 14, "bold"),
    fg="white",
    bg="#1e1e1e"
)
titulo.pack(pady=20)

# ==== Variable para saber qué gramática se seleccionó ====
seleccion_actual = tk.StringVar(value="")

# ==== FUNCIÓN PARA CAMBIAR A LA PANTALLA DE GENERACIÓN ====
def entrar_gramatica(nombre):
    seleccion_actual.set(nombre)
    frame_menu.pack_forget()       
    frame_generador.pack(fill="both", expand=True)
    titulo_generador.config(text=f"Gramática seleccionada: {nombre}")
    resultado.config(text="Presiona 'Generar palabra'")

# ==== BOTONES DE GRAMÁTICA EN EL MENÚ PRINCIPAL ====
for nombre in gramaticas.keys():
    boton = tk.Button(
        frame_menu,
        text=nombre,
        font=("Arial", 12),
        width=22,
        bg="#333",
        fg="white",
        command=lambda n=nombre: entrar_gramatica(n)
    )
    boton.pack(pady=6)


# ==== FRAME PANTALLA DE GENERACIÓN ====
frame_generador = tk.Frame(ventana, bg="#1e1e1e")

titulo_generador = tk.Label(
    frame_generador,
    text="",
    font=("Arial", 14, "bold"),
    fg="#00ff99",
    bg="#1e1e1e"
)
titulo_generador.pack(pady=20)

resultado = tk.Label(
    frame_generador,
    text="",
    font=("Consolas", 14),
    fg="gray",
    bg="#1e1e1e"
)
resultado.pack(pady=25)

def generar_palabra():
    tipo = seleccion_actual.get()
    palabra = gramaticas[tipo]()
    resultado.config(text=f"{palabra}", fg="#00ff99")

boton_generar = tk.Button(
    frame_generador,
    text="Generar palabra",
    command=generar_palabra,
    font=("Arial", 12, "bold"),
    bg="#00aa88",
    fg="white",
    width=20
)
boton_generar.pack(pady=10)

def volver_menu():
    frame_generador.pack_forget()  
    frame_menu.pack(fill="both", expand=True)

boton_volver = tk.Button(
    frame_generador,
    text="Volver al menú principal",
    command=volver_menu,
    font=("Arial", 11),
    bg="#333",
    fg="white",
    width=20
)
boton_volver.pack(pady=10)

ventana.mainloop()
