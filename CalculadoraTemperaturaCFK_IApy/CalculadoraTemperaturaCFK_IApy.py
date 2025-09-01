import tkinter as tk
from tkinter import messagebox

def calcular():
    try:
        if tbCelsius.get():
            c = float(tbCelsius.get())
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, f"{(c * 9/5) + 32:.2f}")
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, f"{c + 273.15:.2f}")
        elif tbFahrenheit.get():
            f = float(tbFahrenheit.get())
            c = (f - 32) * 5/9
            tbCelsius.delete(0, tk.END)
            tbCelsius.insert(0, f"{c:.2f}")
            tbKelvin.delete(0, tk.END)
            tbKelvin.insert(0, f"{c + 273.15:.2f}")
        elif tbKelvin.get():
            k = float(tbKelvin.get())
            c = k - 273.15
            tbCelsius.delete(0, tk.END)
            tbCelsius.insert(0, f"{c:.2f}")
            tbFahrenheit.delete(0, tk.END)
            tbFahrenheit.insert(0, f"{(c * 9/5) + 32:.2f}")
        else:
            messagebox.showwarning("Advertencia", "Ingrese un valor en un campo")
    except:
        messagebox.showerror("Error", "Ingrese un valor numerico valido")

def limpiar():
    tbCelsius.delete(0, tk.END)
    tbFahrenheit.delete(0, tk.END)
    tbKelvin.delete(0, tk.END)

# Crear ventana
ventana = tk.Tk()
ventana.title("Conversor de Temperatura")
ventana.geometry("300x200")

# Crear y posicionar elementos
tk.Label(ventana, text="Celsius:").grid(row=0, column=0, padx=10, pady=5)
tk.Label(ventana, text="Fahrenheit:").grid(row=1, column=0, padx=10, pady=5)
tk.Label(ventana, text="Kelvin:").grid(row=2, column=0, padx=10, pady=5)

tbCelsius = tk.Entry(ventana)
tbFahrenheit = tk.Entry(ventana)
tbKelvin = tk.Entry(ventana)

tbCelsius.grid(row=0, column=1, padx=10, pady=5)
tbFahrenheit.grid(row=1, column=1, padx=10, pady=5)
tbKelvin.grid(row=2, column=1, padx=10, pady=5)

tk.Button(ventana, text="Calcular", command=calcular, width=10).grid(row=3, column=0, pady=10)
tk.Button(ventana, text="Limpiar", command=limpiar, width=10).grid(row=3, column=1, pady=10)

ventana.mainloop()
