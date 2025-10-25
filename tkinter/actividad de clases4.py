import tkinter as tk
ventana = tk.Tk()
ventana.title("contador de clicks")
ventana.geometry("500x400")

titulo= tk.Label(ventana,text="contador de clicks")
titulo.grid(row=0,column=0)

numero = 0

contador = tk.Label(ventana,text=numero)
contador.grid(row=1,column=0)

def click():
    global numero 
    numero +=1
    contador.config(text=numero)

cuenta = tk.Button(ventana,text="click",width=40,height= 20, command=click)
cuenta.grid(row=2,column=3)

ventana.mainloop()