import tkinter as tk

def mostrardatos():
    nombre = txtnombre.get()
    telefono = txttelefono.get()
    apellido = txtapellido.get()
    email = txtemail.get()


    for widget in info.winfo_children():
        widget.destroy()

    tk.Label(info, text=f"Nombre: {nombre}", anchor="w").pack(fill="x")
    tk.Label(info, text=f"Apellido: {apellido}", anchor="w").pack(fill="x")
    tk.Label(info, text=f"Teléfono: {telefono}", anchor="w").pack(fill="x")
    tk.Label(info, text=f"Email: {email}", anchor="w").pack(fill="x")


    txtnombre.delete(0, tk.END)
    txtapellido.delete(0, tk.END)
    txttelefono.delete(0, tk.END)
    txtemail.delete(0, tk.END)


ventana = tk.Tk()


ancho = ventana.winfo_screenwidth()
alto = ventana.winfo_screenheight()
ventana.geometry(f"{ancho}x{alto}")

ventana.title("Formulario Programacion 2 :D ")
ventana.resizable(False, False)


inicio = tk.Label(ventana, text="Formulario de registro", font=("Arial", 24))
lblnombre = tk.Label(ventana, text="Nombre:")
lblapellido = tk.Label(ventana, text="Apellido:")
lblemail = tk.Label(ventana, text="Email:")
lbltelefono = tk.Label(ventana, text="Teléfono:")


txtnombre = tk.Entry(ventana, width=30)
txtapellido = tk.Entry(ventana, width=30)
txtemail = tk.Entry(ventana, width=30)
txttelefono = tk.Entry(ventana, width=30)


inicio.grid(row=0, column=0, columnspan=2, pady=20)

lblnombre.grid(row=1, column=0, sticky="e", padx=5, pady=5)
txtnombre.grid(row=1, column=1, padx=5, pady=5)

lblapellido.grid(row=2, column=0, sticky="e", padx=5, pady=5)
txtapellido.grid(row=2, column=1, padx=5, pady=5)

lblemail.grid(row=3, column=0, sticky="e", padx=5, pady=5)
txtemail.grid(row=3, column=1, padx=5, pady=5)

lbltelefono.grid(row=4, column=0, sticky="e", padx=5, pady=5)
txttelefono.grid(row=4, column=1, padx=5, pady=5)

btnGuardar = tk.Button(ventana, text="Guardar", command=mostrardatos)
btnGuardar.grid(row=5, column=0, columnspan=2, pady=10)


info = tk.Frame(ventana, bd=2, relief="groove")
info.grid(row=6, column=0, columnspan=2, pady=10, sticky="we")

ventana.mainloop()