import tkinter as tk
from tkinter import messagebox

def clicar_numero(valor):
    atual = display.get()
    display.delete(0, tk.END)
    display.insert(tk.END, atual + str(valor))

def clicar_operador(operador):
    atual = display.get()
    if atual and atual[-1] not in '+-*/':
        display.insert(tk.END, operador)

def limpar():
    display.delete(0, tk.END)

def calcular():
    expressao = display.get()
    if not expressao:
        messagebox.showerror("Erro", "Digite uma expressão.")
        return
    try:
        resultado = eval(expressao, {"__builtins__": {}})
        display.delete(0, tk.END)
        display.insert(tk.END, str(resultado))
    except ZeroDivisionError:
        messagebox.showerror("Erro", "Divisão por zero.")
        limpar()
    except Exception:
        messagebox.showerror("Erro", "Expressão inválida.")
        limpar()

# JANELA
janela = tk.Tk()
janela.title("Calculadora - Joseilda")
janela.geometry("300x400")

display = tk.Entry(janela, font=("Arial", 20), bg="#615252", fg="white", bd=0, justify="right")
display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, ipady=20, sticky="nsew")

botoes = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3),
]

for i in range(5):
    janela.grid_rowconfigure(i, weight=1)

for j in range(4):
    janela.grid_columnconfigure(j, weight=1)

for texto, linha, coluna in botoes:

    if texto in '0123456789.':
        cor_bg = "#807676"
        comando = lambda v=texto: clicar_numero(v)

    elif texto in '+-*/':
        cor_bg = "#DF80A9"
        comando = lambda x=texto: clicar_operador(x)

    elif texto == '=':
        cor_bg = "#4CAF50"
        comando = calcular

    else:
        cor_bg = "#9D9BA3"
        comando = limpar

    tk.Button(
        janela,
        text=texto,
        font=("Arial", 18),
        bg=cor_bg,
        fg="white",
        command=comando
    ).grid(row=linha, column=coluna, padx=5, pady=5, sticky="nsew")

janela.mainloop()