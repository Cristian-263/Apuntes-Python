from tkinter import *

def navegar():
    
    def sumar():
        resultado.set(float(num1.get()) + float(num2.get()))
        
    def restar():
        resultado.set(float(num1.get()) - float(num2.get()))
        
    def borrar():
        num1.set("")
        num2.set("")
        resultado.set("")
        
    pantalla2 = Toplevel() # Constructor de ventanas secundarias para que reciban el foco de proceso
    #pantalla2 = Tk() Solo debe construir la pantalla principal
    pantalla2.title("Pantalla destino")
    
    num1 = StringVar()
    num2 = StringVar()
    resultado = StringVar()
     
    Label(pantalla2,text='Primer número',width=15,anchor="center",background="#E6CB9A",foreground="#3B3E6B",font="Arial").grid(row=0,column=0,padx=15,pady=10)
    Entry(pantalla2,justify="center",textvariable=num1,width=40,foreground="red",font="Arial").grid(row=1,column=0,padx=15,pady=5)
    
    Label(pantalla2,text='Segundo número',width=15,anchor="center",background="#E6CB9A",foreground="#3B3E6B",font="Arial").grid(row=2,column=0,padx=15,pady=10)
    Entry(pantalla2,justify="center",textvariable=num2,width=40,foreground="red",font="Arial").grid(row=3,column=0,padx=15,pady=5)
    
    Label(pantalla2,text='Resultado',width=15,anchor="center",background="#E6CB9A",foreground="#3B3E6B",font="Arial").grid(row=4,column=0,padx=15,pady=10)
    Entry(pantalla2,justify="center",textvariable=resultado,state='disabled', width=40,foreground="red",font="Arial").grid(row=5,column=0,padx=15,pady=5)

    Button(pantalla2,text='Sumar',height=5,command=sumar).grid(row=6,column=0,padx=2,pady=10,sticky=E+W,columnspan=2)
    Button(pantalla2,text='Restar',height=5,command=restar).grid(row=6,column=1,padx=2,pady=10,sticky=E+W,columnspan=2)
    Button(pantalla2,text='Borrar',height=5,command=borrar).grid(row=6,column=2,padx=2,pady=10,sticky=E+W,columnspan=2)
    
    pantalla2.mainloop()

pantalla = Tk()
pantalla.title("Prueba interfaz")
pantalla.resizable(1,1)
pantalla.iconbitmap("seta.ico")
#pantalla.geometry("800x500")
#pantalla.config(background="yellow")

Label(pantalla,text='Nombre',width=15,anchor="w",background="#E6CB9A",foreground="#3B3E6B",font="Arial").grid(row=0,column=0,padx=10,pady=10)
Entry(pantalla,justify="center",width=30,foreground="red",font="Arial").grid(row=0,column=1,padx=5,pady=10)

Label(pantalla,text='Apellidos',width=15,anchor="w",background="#E6CB9A",foreground="#3B3E6B",font="Arial").grid(row=1,column=0,padx=10,pady=10)
Entry(pantalla,justify="center",width=30,foreground="red",font="Arial").grid(row=1,column=1,padx=5,pady=10)

Button(pantalla,text='Cerrar',height=5,command=pantalla.destroy).grid(row=2,column=0,padx=10,pady=10,sticky=E+W,columnspan=2)
Button(pantalla,text='Pantalla Altas',height=5,command=navegar).grid(row=3,column=0,padx=10,pady=10,sticky=E+W,columnspan=2)


pantalla.mainloop()