from tkinter import *

root = Tk()
root.title("Ejemplo Grid")
root.resizable(0,0)
root.config(bd=80)
root.iconbitmap('seta.ico')
imagen = PhotoImage(file="seta.png").subsample(1)

Label(root, image = imagen).grid(columnspan=6, row=0, column=0)
Label(root, text="").grid(row=1, column=0)

Label(root, text="Etiqueta 1").grid(row=2,column=0, padx=10, pady=5)
Label(root, text="Etiqueta 2").grid(row=3, column=0, padx=10, pady=5)

Entry(root).grid(row=2, column=1)
Entry(root).grid(row=3, column=1)

Label(root, text="Etiqueta 3").grid(row=2,column=2, padx=5, pady=5)
Label(root, text="Etiqueta 4").grid(row=3,column=2, padx=5, pady=5)

Entry(root).grid(columnspan=3, row=2, column=3)
Entry(root).grid(columnspan=3, row=3, column=3)

Label(root, text="").grid(row=4, column=0)

Label(root, text="Etiqueta 5").grid(row=5,column=0, padx=5, pady=5)
Label(root, text="Etiqueta 6").grid(row=6,column=0, padx=5, pady=5)

Entry(root).grid(row=5,column=1,columnspan=5, pady=5, sticky=EW)
Entry(root).grid(row=6,column=1,columnspan=5, pady=5, sticky=EW)

Button(root, text="Aceptar").grid(row=7, column=0, columnspan=2, sticky=EW)
Button(root, text="Borrar").grid(row=7, column=2, columnspan=4, sticky=EW)

root.mainloop()