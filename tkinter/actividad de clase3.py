import tkinter as tk
ventana = tk.Tk()
ventana.title("lista de tareas")
ventana.geometry("600x800")

titulo = tk.Label(ventana,text="lista de tareas")
titulo.grid(row=0,column=0)

lista=tk.Listbox(ventana, width=60)
lista.grid(row=1,column=0)

elemento = tk.Entry(ventana)
elemento.grid(row=2,column=0)

def agregar():
    agregacion = elemento.get()
    lista.insert(tk.END,agregacion)

boton = tk.Button(ventana,text="agregar elemento",command=agregar)
boton.grid(row=3,column=0)
    
ventana.mainloop()