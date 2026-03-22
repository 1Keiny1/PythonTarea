# López Ruiz Jesus Enrique - 6IV8

from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import os

# Paleta de Colores

bg_principal = "#1e1e1e"
bg_panel = "#252526"
bg_boton = "#3c3c3c"
bg_boton_hover = "#4f4f4f"
texto = "#ffffff"

# Ejercicio 1

trabajadores = []

def Ejercicio1():

    ej1 = Toplevel()
    ej1.title("Sistema de aumento de sueldos")
    ej1.geometry("500x450")
    ej1.config(bg="#252526")

    Label(ej1,
          text="Sistema de aumento de sueldos",
          font=("Segoe UI",16,"bold"),
          fg="white",
          bg="#252526").pack(pady=15)
    
    Label(ej1,text="Nombre del trabajador",
          fg="white",
          bg="#252526").pack()

    nombre = Entry(ej1,width=30)
    nombre.pack(pady=10)

    Label(ej1,text="Sueldo básico",
          fg="white",
          bg="#252526").pack()

    sueldo = Entry(ej1,width=30)
    sueldo.pack(pady=10)

    resultado = Label(ej1,text="", fg="white", bg="#252526", font=("Segoe UI",11))
    resultado.pack(pady=15)

    # función para calcular aumento
    def calcular_aumento(suel):

        if suel < 4000:
            aumento = suel * 0.15
        elif suel <= 7000:
            aumento = suel * 0.10
        else:
            aumento = suel * 0.08

        return suel + aumento

    # procesar datos
    def procesar():

        try:
            nom = nombre.get().strip()
            suel = float(sueldo.get())

            # validar campos vacíos
            if nom == "":
                messagebox.showerror("Error","El nombre no puede estar vacío")
                return

            # validar que el nombre no tenga números
            if not nom.replace(" ","").isalpha():
                messagebox.showerror("Error","El nombre no puede contener números")
                return

            # validar sueldo negativo
            if suel < 0:
                messagebox.showerror("Error","El sueldo no puede ser negativo")
                return

            nuevo = calcular_aumento(suel)

            trabajadores.append((nom,nuevo))

            resultado.config(text=f"Nuevo sueldo: ${nuevo:.2f}")

        except:
            messagebox.showerror("Error","Ingrese datos correctos")


    # mostrar historial
    def ver_historial():

        if len(trabajadores) == 0:
            messagebox.showinfo("Historial","No hay trabajadores registrados")
            return

        texto = ""

        for nom,suel in trabajadores:
            texto += f"{nom} - ${suel:.2f}\n"

        messagebox.showinfo("Historial de trabajadores",texto)

    Button(ej1, text="Calcular aumento", bg="#3c3c3c",
           fg="white", width=20, 
           command=procesar).pack(pady=10)

    Button(ej1,
           text="Mostrar historial", bg="#3c3c3c",
           fg="white", width=20, command=ver_historial).pack(pady=5)

#Ejercicio 2

visitantes = []

def Ejercicio2():

    ej2 = Toplevel()
    ej2.title("Sistema de pago - Parque de diversiones")
    ej2.geometry("500x500")
    ej2.config(bg="#252526")

    Label(ej2, text="Registro de visitantes",
          font=("Segoe UI",16,"bold"), fg="white",
          bg="#252526").pack(pady=15)

    Label(ej2,text="Nombre", fg="white",
          bg="#252526").pack()

    nombre = Entry(ej2,width=30)
    nombre.pack(pady=8)

    Label(ej2,text="Edad", fg="white",
        bg="#252526").pack()

    edad = Entry(ej2,width=30)
    edad.pack(pady=8)

    Label(ej2,text="Cantidad de juegos", fg="white",
        bg="#252526").pack()

    juegos = Entry(ej2,width=30)
    juegos.pack(pady=8)

    resultado = Label(ej2, text="", fg="white",
        bg="#252526", font=("Segoe UI",11))
    resultado.pack(pady=15)

    # función para calcular pago
    def calcular_total(e, j):

        precio = j * 50

        if e < 10:
            descuento = precio * 0.25
        elif e <= 17:
            descuento = precio * 0.10
        else:
            descuento = 0

        total = precio - descuento
        return total

    def procesar():

        try:
            nom = nombre.get().strip()
            e = int(edad.get())
            j = int(juegos.get())

            # validar nombre vacío
            if nom == "":
                messagebox.showerror("Error","El nombre no puede estar vacío")
                return

            # validar nombre sin números
            if not nom.replace(" ","").isalpha():
                messagebox.showerror("Error","El nombre no puede contener números")
                return

            # validar edad negativa
            if e < 0:
                messagebox.showerror("Error","La edad no puede ser negativa")
                return

            # validar juegos negativos
            if j < 0:
                messagebox.showerror("Error","La cantidad de juegos no puede ser negativa")
                return

            total = calcular_total(e,j)

            visitantes.append((nom,e,j,total))

            resultado.config(text=f"Total a pagar: S/ {total:.2f}")

        except:
            messagebox.showerror("Error","Ingrese datos válidos")


    def total_recaudado():

        total = 0

        for v in visitantes:
            total += v[3]

        messagebox.showinfo("Total recaudado",
                            f"El parque ha recaudado: S/ {total:.2f}")

    Button(ej2, text="Calcular pago",
           bg="#3c3c3c", fg="white",
           width=20, command=procesar).pack(pady=10)

    Button(ej2, text="Total recaudado",
           bg="#3c3c3c", fg="white",
           width=20, command=total_recaudado).pack(pady=5)
    
#Ejercicio 3

compras = []

def Ejercicio3():

    ej3 = Toplevel()
    ej3.title("Sistema de descuentos por mes en tienda")
    ej3.geometry("500x500")
    ej3.config(bg="#252526")

    Label(ej3, text="Sistema de descuentos",
        font=("Segoe UI",16,"bold"),
        fg="white",
        bg="#252526").pack(pady=15)
    
    Label(ej3,text="Nombre",
        fg="white",
        bg="#252526").pack()
    
    nombre = Entry(ej3,width=30)
    nombre.pack(pady=8)

    Label(ej3, text="Mes de Compra", fg="white", bg="#252526").pack()
    
    mes = Entry(ej3,width=30)
    mes.pack(pady=8)

    Label(ej3, text="Importe", fg="white",
        bg="#252526").pack()
    
    importe = Entry(ej3,width=30)
    importe.pack(pady=8)

    resul = Label(ej3, text="", fg="white", bg="#252526")
    resul.pack(pady=30)

    # lista de meses
    meses = ["enero","febrero","marzo","abril","mayo","junio",
             "julio","agosto","septiembre","octubre","noviembre","diciembre"]

    # validar mes
    def validar_meses(mss):

        mss = mss.lower()

        if mss in meses:
            return True
        else:
            return False

    # calcular descuento
    def calcular_descuento(mss, imp):

        mss = mss.lower()

        if mss == "julio":
            desc = imp * 0.10
        elif mss == "octubre":
            desc = imp * 0.15
        elif mss == "diciembre":
            desc = imp * 0.20
        else:
            desc = 0

        return imp - desc

    # Procesar la compra
    def procesar():

        try:
            nom = nombre.get().strip()
            mss = mes.get().strip()
            ipm = float(importe.get())

            # validar campos vacíos
            if nom == "" or mss == "":
                messagebox.showerror("Error","No deje campos vacíos")
                return

            # validar nombre (sin números)
            if not nom.replace(" ","").isalpha():
                messagebox.showerror("Error","El nombre no puede contener números o etiquetas")
                return

            # validar mes
            if not validar_meses(mss):
                messagebox.showerror("Error","Mes inválido")
                return

            # validar cantidades negativas
            if ipm < 0:
                messagebox.showerror("Error","El importe no puede ser negativo")
                return

            total = calcular_descuento(mss, ipm)

            compras.append((nom, mss, ipm, total))

            resul.config(text=f"Total a pagar: ${total:.2f}")

        except:
            messagebox.showerror("Error","Ingrese datos correctos")

    def ver_compras():

        if len(compras) == 0:
            messagebox.showinfo("Compras","No hay compras registradas")
            return

        texto = ""

        for nom, mss, ipm, total in compras:
            texto += f"{nom} - {mss} - ${ipm:.2f} - ${total:.2f}\n"

        messagebox.showinfo("Lista de compras", texto)

    # Total vendido
    def total_vendido():

        total = 0

        for c in compras:
            total += c[3]

        messagebox.showinfo("Total vendido", f"Total vendido hoy: ${total:.2f}")

    Button(ej3, text="Calcular total", bg="#3c3c3c",
           fg="white", width=20, command=procesar).pack(pady=10)

    Button(ej3, text="Total vendido", bg="#3c3c3c",
           fg="white", width=20, command=total_vendido).pack(pady=5)
    
    Button(ej3, text="Ver compras", bg="#3c3c3c",
       fg="white", width=20, command=ver_compras).pack(pady=5)

#Ejercicio 4

def Ejercicio4():

    ej4 = Toplevel()
    ej4.title("Validación de número menor que 10")
    ej4.geometry("500x400")
    ej4.config(bg="#252526")

    Label(ej4, text="Validar número menor que 10", font=("Segoe UI",16,"bold"),
          fg="white", bg="#252526").pack(pady=15)

    Label(ej4, text="Ingrese un número entero",
        fg="white", bg="#252526").pack()

    numero = Entry(ej4,width=30)
    numero.pack(pady=10)

    resultado = Label(ej4, text="", fg="white",
        bg="#252526", font=("Segoe UI",11))
    resultado.pack(pady=20)

    intentos = 0

    def validar():

        nonlocal intentos

        try:
            n = int(numero.get())
            intentos += 1

            # validar condición
            if n < 10:
                resultado.config(
                    text=f"Número correcto: {n}\nIntentos realizados: {intentos}"
                )
            else:
                messagebox.showerror(
                    "Error",
                    "El número debe ser menor que 10"
                )

                numero.delete(0,END)
        except:
            messagebox.showerror(
                "Error",
                "Ingrese solo números enteros"
            )

            numero.delete(0,END)

    Button(ej4, text="Validar número", bg="#3c3c3c",
           fg="white", width=20, command=validar).pack(pady=10)

#Ejercicio 5

def Ejercicio5():

    ej5 = Toplevel()
    ej5.title("Validación de número en rango")
    ej5.geometry("500x400")
    ej5.config(bg="#252526")

    Label(ej5, text="Validar número entre 0 y 20",font=("Segoe UI",16,"bold"),
            fg="white", bg="#252526").pack(pady=15)

    Label(ej5, text="Ingrese un número entero",
            fg="white", bg="#252526").pack()

    numero = Entry(ej5,width=30)
    numero.pack(pady=10)

    resultado = Label(ej5, text="", fg="white",
            bg="#252526", font=("Segoe UI",11))
    resultado.pack(pady=20)

    intentos = 0

    # función reutilizable
    def validar_rango(n):

        if n > 0 and n < 20:
            return True
        else:
            return False

    def procesar():

        nonlocal intentos

        try:
            n = int(numero.get())
            intentos += 1

            if validar_rango(n):
                resultado.config(text=f"Número válido: {n}\nIntentos realizados: {intentos}")
            else:
                messagebox.showerror("Error", "El número debe estar entre 0 y 20")
                numero.delete(0,END)
        except:
            messagebox.showerror(
                "Error",
                "Ingrese solo números enteros"
            )

            numero.delete(0,END)

    Button(ej5, text="Validar número", bg="#3c3c3c",
           fg="white", width=20, command=procesar).pack(pady=10)

# Ejercicio 6

def Ejercicio6():

    ej6 = Toplevel()
    ej6.title("Registro de intentos de validación")
    ej6.geometry("500x450")
    ej6.config(bg="#252526")

    Label(ej6, text="Validar número entre 0 y 20",
        font=("Segoe UI",16,"bold"), fg="white", bg="#252526").pack(pady=15)

    Label(ej6,text="Ingrese un número entero",
        fg="white", bg="#252526").pack()

    numero = Entry(ej6,width=30)
    numero.pack(pady=10)

    resultado = Label(ej6, text="", fg="white",
        bg="#252526", font=("Segoe UI",11))
    resultado.pack(pady=20)

    intentos = []
    incorrectos = 0

    # función reutilizable
    def validar_rango(n):

        if n > 0 and n < 20:
            return True
        else:
            return False

    def procesar():

        nonlocal incorrectos

        try:
            n = int(numero.get())

            if validar_rango(n):

                intentos.append((n,"Correcto"))

                resultado.config(
                    text=f"Número correcto: {n}\nIntentos incorrectos: {incorrectos}"
                )

            else:

                intentos.append((n,"Incorrecto"))

                incorrectos += 1

                messagebox.showerror(
                    "Error",
                    "El número debe estar entre 0 y 20"
                )

                numero.delete(0,END)

        except:

            messagebox.showerror(
                "Error",
                "Ingrese solo números enteros"
            )

            numero.delete(0,END)

    def ver_historial():

        if len(intentos) == 0:
            messagebox.showinfo("Historial","No hay intentos registrados")
            return

        texto = "Número   |   Estado\n"
        texto += "--------------------\n"

        for num,estado in intentos:
            texto += f"{num}   |   {estado}\n"

        messagebox.showinfo("Historial de intentos", texto)

    Button(ej6, text="Validar número", bg="#3c3c3c",
        fg="white", width=20, command=procesar).pack(pady=10)

    Button(ej6, text="Ver historial", bg="#3c3c3c",
        fg="white", width=20, command=ver_historial).pack(pady=5)

#Ejercicio 7

def Ejercicio7():

    ej7 = Toplevel()
    ej7.title ("Suma de números enteros")
    ej7.geometry("500x500")
    ej7.config(bg="#252526")

    Label(ej7, text="Suma de los primeros 'n' números",
        font=("Segoe UI",16,"bold"),
        fg="white", bg="#252526").pack()
    
    Label(ej7, text="Ingrese un número",
        fg="white", bg="#252526").pack()
    
    numero = Entry(ej7, width=30)
    numero.pack(pady=10)

    resul = Label(ej7, text="", fg="white",
        bg="#252526", font=("Segoe UI", 11), justify="left")
    resul.pack(pady=20)

    def calcular():

        try:
            n = int(numero.get())

            # Validar positivo
            if n <= 0:
                messagebox.showerror("Error","El número debe ser positivo")
                return
            
            suma = 0
            secuencia = ""
            numeros = []

            for i in range(1, n+1):
                suma += i
                numeros.append(str(i))

            secuencia = " + ".join(numeros)

            resul.config(text=f"Secuencia:\n{secuencia}\n\nSuma total: {suma}")

        except:
            messagebox.showerror("Error","Ingrese un número válido")

    Button(ej7, text="Calcular suma", bg="#3c3c3c",
        fg="white", width=20, command=calcular).pack(pady=10)
    
#Ejercicio 8

def Ejercicio8():

    ej8 = Toplevel()
    ej8.title("Sistema de suma acumulativa")
    ej8.geometry("500x500")
    ej8.config(bg="#252526")

    Label(ej8, text="Suma acumulativa", font=("Segoe UI",16,"bold"),
        fg="white", bg="#252526").pack(pady=15)

    Label(ej8, text="Ingrese un número (0 para finalizar)",
        fg="white", bg="#252526").pack()

    numero = Entry(ej8,width=30)
    numero.pack(pady=10)

    resul = Label(ej8, text="", fg="white",
        bg="#252526", font=("Segoe UI",11), justify="left")
    resul.pack(pady=20)

    numeros = []
    suma = 0

    def agregar():

        nonlocal suma

        try:
            n = int(numero.get())

            if n == 0:
                if len(numeros) == 0:
                    messagebox.showinfo("Resultado","No se ingresaron números")
                    return
                lista = ", ".join(str(i) for i in numeros)
                resul.config(
                    text=f"Lista: {lista}\n\nCantidad: {len(numeros)}\nSuma total: {suma}"
                )
                return

            numeros.append(n)
            suma += n
            resul.config(
                text=f"Suma acumulada: {suma}"
            )

            numero.delete(0,END)

        except:
            messagebox.showerror("Error","Ingrese solo números")

    Button(ej8, text="Agregar número", bg="#3c3c3c",
        fg="white", width=20, command=agregar).pack(pady=10)

#Ejercicio 9

def Ejercicio9():

    ej9 = Toplevel()
    ej9.title("Suma hasta superar 100")
    ej9.geometry("500x500")
    ej9.config(bg="#252526")

    Label(ej9,
        text="Suma de números hasta superar 100",
        font=("Segoe UI",16,"bold"),
        fg="white",
        bg="#252526").pack(pady=15)

    Label(ej9,
        text="Ingrese un número entero",
        fg="white",
        bg="#252526").pack()

    numero = Entry(ej9,width=30)
    numero.pack(pady=10)

    resul = Label(ej9,
        text="",
        fg="white",
        bg="#252526",
        font=("Segoe UI",11),
        justify="left")
    resul.pack(pady=20)

    numeros = []
    suma = 0

    def agregar():

        nonlocal suma

        try:
            n = int(numero.get())

            numeros.append(n)
            suma += n

            # mostrar suma parcial
            resul.config(text=f"Suma parcial: {suma}")

            numero.delete(0,END)

            # detener cuando supere 100
            if suma > 100:

                lista = ", ".join(str(i) for i in numeros)

                resul.config(
                    text=f"Suma final: {suma}\n\n"
                         f"Cantidad de números: {len(numeros)}\n"
                         f"Lista: {lista}"
                )

                messagebox.showinfo(
                    "Límite alcanzado",
                    "La suma ha superado 100"
                )

                boton_agregar.config(state="disabled")

        except:
            messagebox.showerror("Error","Ingrese solo números")

    boton_agregar = Button(ej9,
        text="Agregar número",
        bg="#3c3c3c",
        fg="white",
        width=20,
        command=agregar)

    boton_agregar.pack(pady=10)

# Ejercicio 10

trabajadores = []

def Ejercicio10():

    ej10 = Toplevel()
    ej10.title("Sistema de pago de trabajadores")
    ej10.geometry("520x600")
    ej10.config(bg="#252526")

    Label(ej10,
        text="Sistema de pago de trabajadores",
        font=("Segoe UI",16,"bold"),
        fg="white",
        bg="#252526").pack(pady=15)

    Label(ej10,text="Nombre del trabajador",fg="white",bg="#252526").pack()
    nombre = Entry(ej10,width=30)
    nombre.pack(pady=5)

    Label(ej10,text="Horas normales trabajadas",fg="white",bg="#252526").pack()
    horas_normales = Entry(ej10,width=30)
    horas_normales.pack(pady=5)

    Label(ej10,text="Pago por hora normal",fg="white",bg="#252526").pack()
    pago_hora = Entry(ej10,width=30)
    pago_hora.pack(pady=5)

    Label(ej10,text="Horas extras trabajadas",fg="white",bg="#252526").pack()
    horas_extras = Entry(ej10,width=30)
    horas_extras.pack(pady=5)

    Label(ej10,text="Número de hijos",fg="white",bg="#252526").pack()
    hijos = Entry(ej10,width=30)
    hijos.pack(pady=5)

    resul = Label(ej10, text="", fg="white", bg="#252526", font=("Segoe UI",11), justify="left")
    resul.pack(pady=20)

    def registrar():

        try:
            nom = nombre.get().strip()
            hn = float(horas_normales.get())
            ph = float(pago_hora.get())
            he = float(horas_extras.get())
            nh = int(hijos.get())

            # Validación
            if nom == "":
                messagebox.showerror("Error","El nombre no puede estar vacío")
                return

            if not nom.replace(" ","").isalpha():
                messagebox.showerror("Error","El nombre no puede tener números")
                return

            if hn < 0 or ph < 0 or he < 0 or nh < 0:
                messagebox.showerror("Error","No se permiten valores negativos")
                return

            # Operaciones
            pago_normal = hn * ph
            pago_extra = he * (ph * 1.5)
            bono_hijos = nh * 0.5 * he * ph

            total = pago_normal + pago_extra + bono_hijos

            trabajadores.append({
                "nombre": nom,
                "pago_normal": pago_normal,
                "pago_extra": pago_extra,
                "bono_hijos": bono_hijos,
                "total": total
            })

            resul.config(
                text=f"Pago horas normales: ${pago_normal:.2f}\n"
                     f"Pago horas extras: ${pago_extra:.2f}\n"
                     f"Bonificación hijos: ${bono_hijos:.2f}\n\n"
                     f"Pago total: ${total:.2f}"
            )

            nombre.delete(0,END)
            horas_normales.delete(0,END)
            pago_hora.delete(0,END)
            horas_extras.delete(0,END)
            hijos.delete(0,END)

        except:
            messagebox.showerror("Error","Ingrese datos válidos")

    def reporte():

        if len(trabajadores) == 0:
            messagebox.showinfo("Reporte","No hay trabajadores registrados")
            return

        texto = "REPORTE DE PAGOS\n\n"
        total_general = 0

        for t in trabajadores:

            texto += (
                f"Nombre: {t['nombre']}\n"
                f"Pago normal: ${t['pago_normal']:.2f}\n"
                f"Pago extra: ${t['pago_extra']:.2f}\n"
                f"Bonificación hijos: ${t['bono_hijos']:.2f}\n"
                f"Pago total: ${t['total']:.2f}\n"
                f"---------------------------\n"
            )

            total_general += t["total"]

        texto += f"\nTOTAL PAGADO A TRABAJADORES: ${total_general:.2f}"

        messagebox.showinfo("Reporte de pagos", texto)

    Button(ej10, text="Registrar trabajador", bg="#3c3c3c", fg="white", width=22, command=registrar).pack(pady=10)

    Button(ej10, text="Mostrar reporte", bg="#3c3c3c", fg="white", width=22, command=reporte).pack(pady=5)

# Menú Inicial

def abrir():

    window = Tk()
    window.title("Ejercicios Parcial 1")
    window.geometry("1200x900")
    window.config(bg="#1e1e1e")

    Label(window,
        text="Ejercicios Parcial 1",
        font=("Segoe UI",28,"bold"),
        fg="white",
        bg="#1e1e1e").pack(pady=40)

    frame = Frame(window, bg="#252526", padx=40, pady=40)
    frame.pack()

    ejercicios = [
        ("Ejercicio 1", Ejercicio1),
        ("Ejercicio 2", Ejercicio2),
        ("Ejercicio 3", Ejercicio3),
        ("Ejercicio 4", Ejercicio4),
        ("Ejercicio 5", Ejercicio5),
        ("Ejercicio 6", Ejercicio6),
        ("Ejercicio 7", Ejercicio7),
        ("Ejercicio 8", Ejercicio8),
        ("Ejercicio 9", Ejercicio9),
        ("Ejercicio 10", Ejercicio10)
    ]

    for i,(texto_boton,funcion) in enumerate(ejercicios):

        Button(frame, text=texto_boton, font=("Segoe UI",13,"bold"), width=18, height=2, bg="#3c3c3c", fg="white", activebackground="#4f4f4f", activeforeground="white", bd=0, command=funcion).grid(row=i//2, column=i%2, padx=20, pady=15)

def abrir():

    window = Tk()
    window.title("Ejercicios Parcial 1")
    window.geometry("1000x700")
    window.config(bg="#1e1e1e")

    Label(window, text="Ejercicios Parcial 1", font=("Segoe UI",28,"bold"), fg="white", bg="#1e1e1e").pack(pady=40)

    frame = Frame(window, bg="#252526", padx=40, pady=40)
    frame.pack()

    ejercicios = [
        ("Ejercicio 1", Ejercicio1),
        ("Ejercicio 2", Ejercicio2),
        ("Ejercicio 3", Ejercicio3),
        ("Ejercicio 4", Ejercicio4),
        ("Ejercicio 5", Ejercicio5),
        ("Ejercicio 6", Ejercicio6),
        ("Ejercicio 7", Ejercicio7),
        ("Ejercicio 8", Ejercicio8),
        ("Ejercicio 9", Ejercicio9),
        ("Ejercicio 10", Ejercicio10)
    ]

    for i,(texto_boton,funcion) in enumerate(ejercicios):

        Button(frame, text=texto_boton, font=("Segoe UI",13,"bold"), width=18, height=2, bg="#3c3c3c", fg="white", activebackground="#4f4f4f", activeforeground="white", bd=0, command=funcion).grid(row=i//2, column=i%2, padx=20, pady=15)

    Button(window, text="Salir", font=("Segoe UI",12,"bold"), width=20, bg="#c42b1c", fg="white", activebackground="#a1261a", bd=0, command=window.destroy).pack(pady=20)

    window.mainloop()