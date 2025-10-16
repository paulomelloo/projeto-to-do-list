# To-Do List com Interface Gráfica (Tkinter)
import tkinter as tk
from tkinter import messagebox

class Tarefa:
    def __init__(self, descricao):
        self.descricao = descricao
        self.concluida = False

    def __str__(self):
        status = "[x]" if self.concluida else "[ ]"
        return f"{status} {self.descricao}"

class ToDoApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Estudos para Devops")
        self.tarefas = []

        self.frame = tk.Frame(root)
        self.frame.pack(padx=10, pady=10)

        self.entry = tk.Entry(self.frame, width=30)
        self.entry.grid(row=0, column=0, padx=5)
        self.add_btn = tk.Button(self.frame, text="Adicionar", command=self.adicionar_tarefa)
        self.add_btn.grid(row=0, column=1, padx=5)

        self.listbox = tk.Listbox(self.frame, width=45, selectmode=tk.SINGLE)
        self.listbox.grid(row=1, column=0, columnspan=2, pady=5)

        self.concluir_btn = tk.Button(self.frame, text="Concluir", command=self.concluir_tarefa)
        self.concluir_btn.grid(row=2, column=0, pady=5, sticky="ew")
        self.remover_btn = tk.Button(self.frame, text="Remover", command=self.remover_tarefa)
        self.remover_btn.grid(row=2, column=1, pady=5, sticky="ew")

        self.atualizar_lista()

    def adicionar_tarefa(self):
        desc = self.entry.get().strip()
        if desc:
            self.tarefas.append(Tarefa(desc))
            self.entry.delete(0, tk.END)
            self.atualizar_lista()
        else:
            messagebox.showwarning("Aviso", "Descrição não pode ser vazia.")

    def atualizar_lista(self):
        self.listbox.delete(0, tk.END)
        for tarefa in self.tarefas:
            self.listbox.insert(tk.END, str(tarefa))

    def concluir_tarefa(self):
        idx = self.listbox.curselection()
        if idx:
            self.tarefas[idx[0]].concluida = True
            self.atualizar_lista()
        else:
            messagebox.showinfo("Info", "Selecione uma tarefa para concluir.")

    def remover_tarefa(self):
        idx = self.listbox.curselection()
        if idx:
            self.tarefas.pop(idx[0])
            self.atualizar_lista()
        else:
            messagebox.showinfo("Info", "Selecione uma tarefa para remover.")

if __name__ == "__main__":
    root = tk.Tk()
    app = ToDoApp(root)
    root.mainloop()
