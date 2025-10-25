import tkinter as tk
ventana = tk.Tk()
ventana.title("conversor de temperatura")
ventana.geometry("600x800")

titulo = tk.Label(ventana,text="conversor de grados")
titulo.grid(row=0,column=0)

grados = tk.Label(ventana, text="ingrese los grados a convertir:")
grados.grid(row=1,column=0)

grados_int = tk.Entry(ventana)
grados_int.grid(row=2,column=0)

boto = tk.Label(ventana,text="los grados ingresados son:")
boto.grid(row=3,column=0)

respuesta = tk.Label(ventana,text="")
respuesta.grid(row=5,column=0)

def celsius_become_fahrenheit():
    ingreso = grados_int.get()
    try :
        ingreso = float(ingreso)
    except ValueError:
        ingreso=0
    resultado = (ingreso*1.8)+32
    respuesta.config(text=f"{ingreso}grados celsius son iguales a {resultado}grados fahrenheit")

def fahrenheit_become_celsius():
    ingreso = grados_int.get()
    try :
        ingreso = float(ingreso)
    except ValueError:
        ingreso=0
    resultado = (ingreso-32)/1.8
    respuesta.config(text=f"{ingreso}grados fahrenheit son iguales a {resultado}grados celsius")

boton1 = tk.Button(ventana,text="celsius a convertir en fahrenheit",command=celsius_become_fahrenheit)
boton1.grid(row=4,column = 1)

boton2 = tk.Button(ventana,text="fahrenheit a convertir en celsius",command=fahrenheit_become_celsius)
boton2.grid(row=4,column = 2)

ventana.mainloop()