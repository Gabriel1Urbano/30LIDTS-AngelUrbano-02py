import tkinter as tkt

ventana = tkt.Tk()
ventana.title("Practica 02 Py")
ventana.geometry("500x500")
lbNombre= tkt.Label(ventana, text="Ingrese Nombre : ") 
lbNombre.place(x=120,y=100)
entrada = tkt.Entry()
entrada.place(x=120,y=160, width=200)
btnAceptar = tkt.Button(text="Aceptar")
btnAceptar.place(x=150,y=200)
btnCancelar = tkt.Button(text="Cancelar")
btnCancelar.place(x=280,y=200)
ventana.mainloop()