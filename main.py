# Importamos la libreria Tkinter
import tkinter as tk
from tkinter import messagebox

# Creamos una clase para aplicar Programación Orientada a Objetos
class AplicacionGUI:

    def __init__(self, ventana):

        # Configuración de la ventana principal
        self.ventana = ventana
        self.ventana.title("Registro de Inventario - Aplicación GUI")
        self.ventana.geometry("400x300")

        # ---------- Etiqueta ----------
        self.label = tk.Label(ventana, text="Ingrese el nombre del producto:")
        self.label.pack(pady=5)

        # ---------- Campo de texto ----------
        self.campo_texto = tk.Entry(ventana, width=40)
        self.campo_texto.pack(pady=5)

        # ---------- Botones ----------
        self.boton_agregar = tk.Button(
            ventana,
            text="Agregar",
            command=self.agregar_dato
        )
        self.boton_agregar.pack(pady=5)

        self.boton_limpiar = tk.Button(
            ventana,
            text="Limpiar",
            command=self.limpiar_dato
        )
        self.boton_limpiar.pack(pady=5)

        # ---------- Lista de datos ----------
        self.lista = tk.Listbox(ventana, width=50, height=10)
        self.lista.pack(pady=10)

    # ---------- Evento botón agregar ----------
    def agregar_dato(self):
        texto = self.campo_texto.get()

        if texto != "":
            self.lista.insert(tk.END, texto)
            self.campo_texto.delete(0, tk.END)
        else:
            messagebox.showwarning(title="Aviso", message="Ingrese un dato primero")

    # ---------- Evento botón limpiar ----------
    def limpiar_dato(self):
        seleccion = self.lista.curselection()

        if seleccion:
            self.lista.delete(seleccion)
        else:
            self.lista.delete(0, tk.END)

# ---------- Programa principal ----------
ventana = tk.Tk()

app = AplicacionGUI(ventana)

ventana.mainloop()