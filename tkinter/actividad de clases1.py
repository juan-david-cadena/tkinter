import tkinter as tk
ventana = tk.Tk()
ventana.title("formulario de registro")
ventana.geometry("400x600")
regis = tk.Label(ventana,text="este es un registro",)
regis.grid(row=0,column=0)

nombre = tk.Label(ventana,text="ingrese su nombre")
nombre.grid(row=2,column=0)
nombre_in = tk.Entry(ventana)
nombre_in.grid(row=3,column=0)

edad = tk.Label(ventana,text="ingrese su edad")
edad.grid(row=5,column=0)
edad_in = tk.Entry(ventana)
edad_in.grid(row=6,column=0)

correo = tk.Label(ventana,text="ingrese su correo")
correo.grid(row=8,column=0)
correo_in = tk.Entry(ventana)
correo_in.grid(row=9,column=0)

datos = tk.Label(ventana,text="")
datos.grid(row=12,column=0)

def datos_cal():
    lista_datos=[nombre_in.get(),edad_in.get(),correo_in.get()]
    datos.config(text = f"hola {lista_datos[0]} tienes {lista_datos[1]} y tu correo es {lista_datos[2]}")

boton = tk.Button(ventana,text="enviar",command=datos_cal)
boton.grid(row=11,column=0)

ventana.mainloop()