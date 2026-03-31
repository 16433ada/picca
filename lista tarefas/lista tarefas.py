## 💡 Projeto: App de Lista de Tarefas (To-Do List)

## Simples, útil e dá para melhorar muito.

## 🧱 Funcionalidades
## Adicionar tarefa
## Remover tarefa
## Marcar como feita
## Guardar tarefas num ficheiro

import tkinter as tk
from tkinter import messagebox

tarefas = []

def adicionar_tarefa():
    tarefa = entry.get()
    if tarefa != "":
        listbox.insert(tk.END, tarefa)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Aviso", "Escreve uma tarefa!")

def remover_tarefa():
    selecionada = listbox.curselection()[0]
    listbox.delete(selecionada)
    messagebox.showwarning("Aviso", "Seleciona uma tarefa!")

def guardar_tarefas():
    with open("tarefas.txt", "w") as fp:
        tarefas = listbox.get(0, tk.END)
        for t in tarefas:
            fp.write(t + "\n")
    messagebox.showinfo("Guardado", "Tarefas guardadas!")

def carregar_tarefas():
    with open("tarefas.txt", "r") as fp:
        for linha in fp:
            listbox.insert(tk.END, linha.strip())


root = tk.Tk()
root.title("To-Do App")

entry = tk.Entry(root, width=40)
entry.pack(pady=10)

btn_add = tk.Button(root, text="Adicionar", command=adicionar_tarefa)
btn_add.pack()

listbox = tk.Listbox(root, width=50)
listbox.pack(pady=10)

btn_remove = tk.Button(root, text="Remover", command=remover_tarefa)
btn_remove.pack()

btn_save = tk.Button(root, text="Guardar", command=guardar_tarefas)
btn_save.pack()

carregar_tarefas()

root.mainloop()