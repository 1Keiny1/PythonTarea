import tkinter as tk
import Ejercicios_LRJE

# Credenciales
USUARIO_VALIDO = "admin"
CONTRASENA_VALIDA = "1234"

bg_principal = "#252526"
bg_boton = "#3c3c3c"
texto = "white"

def login():
    user = entry_usuario.get().strip()
    pwd = entry_pass.get().strip()

    if user == "" or pwd == "":
        lbl_msg.config(text="No deje campos vacíos", fg="red")
        return

    if user == USUARIO_VALIDO and pwd == CONTRASENA_VALIDA:
        root.destroy()
        Ejercicios_LRJE.abrir()
    else:
        lbl_msg.config(text="Usuario o contraseña no válido", fg="red")

# Ventana principal
root = tk.Tk()
root.title("Inicio de sesión")
root.geometry("350x250")
root.config(bg=bg_principal)

# Título
tk.Label(root, text="Inicio de sesión", font=("Segoe UI",16,"bold"), fg="white", bg=bg_principal).pack(pady=15)

# Usuario
tk.Label(root, text="Usuario", fg="white", bg=bg_principal).pack()

entry_usuario = tk.Entry(root, width=25)
entry_usuario.pack(pady=5)

# Contraseña
tk.Label(root, text="Contraseña", fg="white", bg=bg_principal).pack()

entry_pass = tk.Entry(root, show="*", width=25)
entry_pass.pack(pady=5)

# Botón
tk.Button(root, text="Iniciar sesión", bg=bg_boton, fg="white", width=20, command=login).pack(pady=15)

lbl_msg = tk.Label(root, text="", fg="red", bg=bg_principal)
lbl_msg.pack()

root.mainloop()