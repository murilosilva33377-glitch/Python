import tkinter as tk
from tkinter import messagebox

produtos = []

menu = tk.Tk()
menu.title("Beta Interface")
menu.geometry("400x450")


def atualizar_lista():
    lista.delete(0, tk.END)
    for produto in produtos:
        lista.insert(tk.END, produto)


def sair():
    menu.destroy()


def salvar_produto():
    nome = entrada_nome.get().strip()
    if nome.replace(" ", "").isalpha() and nome != "":
        nome_formatado = nome.title()
        
        
        if nome_formatado in produtos:
            messagebox.showwarning("Aviso", f"O produto '{nome_formatado}' já está cadastrado!")
            return
            
        produtos.append(nome_formatado)
        atualizar_lista()
        messagebox.showinfo(
            "Sucesso", f"Produto {nome_formatado} armazenado com sucesso!"
        )
        entrada_nome.delete(0, tk.END)
    else:
        messagebox.showerror(
            "Erro de Validação", f"O produto '{nome}' é inválido!\nDigite apenas letras."
        )


def excluir_selecionado():
    try:
        
        indice = lista.curselection()[0]
        nome = lista.get(indice)
        
       
        produtos.remove(nome)
        atualizar_lista()
        
        messagebox.showinfo("Sucesso", f"Produto '{nome}' removido com sucesso!")
    except IndexError:
        
        messagebox.showwarning("Aviso", "Por favor, selecione um produto na lista para excluir!")


tk.Label(
    menu, text="Interface - Loja ", font=("Arial", 16), pady=10
).pack()

tk.Label(menu, text="Digite o nome do produto:", font=("Arial", 11)).pack(pady=5)

entrada_nome = tk.Entry(menu, font=("Arial", 12), width=30)
entrada_nome.pack(pady=5)

botao_salvar = tk.Button(
    menu,
    text="Salvar produto",
    font=("Arial", 11),
    command=salvar_produto,
    bg="#2ecc71",
    fg="white",
    activebackground="#27ae60",
)
botao_salvar.pack(pady=5)

lista = tk.Listbox(menu, width=30, height=10, font=("Arial", 10))
lista.pack(pady=10)


botao_excluir = tk.Button(
    menu,
    text="Excluir produto Selecionado",
    font=("Arial", 11),
    command=excluir_selecionado,
    bg="#e74c3c",
    fg="white",
    activebackground="#c0392b",
)
botao_excluir.pack(pady=5)

botao_sair = tk.Button(
    menu, text="Sair", font=("Arial", 11), 
    command=sair, 
    bg="#d79942", 
    fg="white"
)
botao_sair.pack(pady=10)

menu.mainloop()
