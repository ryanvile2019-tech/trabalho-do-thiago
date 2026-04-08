import requests as rq
import tkinter as tk
from tkinter import messagebox as mb
import goku_classe1 as gc
from repositorio import Repositorio


repo= Repositorio()

def botaocomparar():

    id1 = id_entrada.get()
    if not id1:
        mb.showwarning("Aviso", "Digite um ID no campo para comparar.")
        return
        
    from tkinter import simpledialog
    id2 = simpledialog.askstring("Comparar", "Digite o ID do segundo time:")
    
    if id2:
        resultado = repo.comparar_times(id1, id2)
        if resultado:
            mb.showinfo("Resultado da Batalha", resultado)
        else:
            mb.showerror("Erro", "Um ou ambos os IDs não foram encontrados.")




def botaosalvar(id_entrada, nometime_entrada, nome_entrada, nome2_entrada, nome3_entrada):

    if not all([id_entrada, nometime_entrada, nome_entrada, nome2_entrada, nome3_entrada]):
        mb.showerror("Erro", "Preencha todos os campos antes de salvar!")
        return

    try:

        repo.criartime(
            id=id_entrada,
            nome=nometime_entrada,
            p1=nome_entrada,
            p2=nome2_entrada,
            p3=nome3_entrada
        )
        mb.showinfo("Sucesso", "Time guardado com sucesso!")
        
    except (IndexError, KeyError):

        mb.showerror("Erro de Personagem", 
                     "Um ou mais personagens não foram encontrados.\n"
                     "Verifica se escreveste os nomes corretamente (ex: Goku, Vegeta).")
    except Exception as e:
        mb.showerror("Erro Inesperado", f"Ocorreu um erro: {e}")

def botaobuscar():
    print(repo.buscartime(id_entrada.get()))
def apagarotime():
    repo.removertime(id_entrada.get())
    mb.showinfo("Sucesso", "Time removido com sucesso!")
def botaoatualizar():
    v_id = id_entrada.get()
    v_nome = nometime_entrada.get()
    v_p1 = nome_entrada.get()
    v_p2 = nome2_entrada.get()
    v_p3 = nome3_entrada.get()


    if not all([v_id, v_nome, v_p1, v_p2, v_p3]):
        mb.showerror("Erro", "Preencha todos os campos!")
        return

    try:

        repo.editartime(v_id, v_nome, v_p1, v_p2, v_p3)
        mb.showinfo("Sucesso", "Time e Ki atualizados!")
        
    except (IndexError, KeyError):

        mb.showerror("Erro de Personagem", 
                     "Um ou mais personagens não foram encontrados.\n"
                     "Verifica se escreveste os nomes corretamente (ex: Goku, Vegeta).")
    except Exception as e:
        mb.showerror("Erro Inesperado", f"Ocorreu um erro: {e}")

def listartime():
    for i in repo.listadetimes:
        print(i)
def selection_sort():
    n = len(repo.listadetimes)
    

    for i in range(n):

        min_idx = i
        
        for j in range(i+1, n):
            x=repo.listadetimes[j]
            y=repo.listadetimes[min_idx]
            if x.id < y.id:
                min_idx = j
                

        repo.listadetimes[i], repo.listadetimes[min_idx] = repo.listadetimes[min_idx], repo.listadetimes[i]
    for i in repo.listadetimes:
        print(i)
    

janela= tk.Tk()

janela.title("Dragon Ball")
janela.geometry("600x500")
janela.resizable(0,0)
janela.config(bg= "#0E232E")




id= tk.Label(janela, text="ID do time:", font= "Arial 14 bold", fg= "#B8B332", bg= "#0E232E", border=0)
id.place(x=20,y=310)

id_entrada= tk.Entry(janela, font="Arial 12", border=2)
id_entrada.place(x=20,y=345)

nome= tk.Label(janela, text= "Digite o nome do seu personagem 1: ", font= "Arial 14 bold ", fg= "#B8B332", bg= "#0E232E", border=0)
nome.place(x=20,y=30 )

nome_entrada= tk.Entry(janela, font= "Arial 12", border=2)
nome_entrada.place(x= 20,y= 65)

nome2= tk.Label(janela, text= "Digite o nome do seu personagem 2: ", font= "Arial 14 bold ", fg= "#B8B332", bg= "#0E232E", border=0)
nome2.place(x=20,y=100 )

nome2_entrada= tk.Entry(janela, font= "Arial 12", border=2)
nome2_entrada.place(x= 20,y= 135)

nome3= tk.Label(janela, text= "Digite o nome do seu personagem 3: ", font= "Arial 14 bold ", fg= "#B8B332", bg= "#0E232E", border=0)
nome3.place(x=20,y=170 )

nome3_entrada= tk.Entry(janela, font= "Arial 12", border=2)
nome3_entrada.place(x=20,y=205)

nometime= tk.Label(janela, text= "Digite o nome do seu time: ", font= "Arial 14 bold ", fg= "#B8B332", bg= "#0E232E", border=0)
nometime.place(x= 20,y= 240 )

nometime_entrada= tk.Entry(janela, font= "Arial 12", border=2)
nometime_entrada.place(x= 20,y= 275)

lista_personagem_entrada= tk.Button(janela, text= "Listar time", font= "Arial 16", fg= "Black", bg= "#1D8F7E", border=2,command=lambda: listartime())
lista_personagem_entrada.place(x=440, y=300)


bt_buscar= tk.Button(janela, text= "Buscar time", font= "Arial 16", fg= "Black", bg= "#328EB8", border= 2,command=lambda: botaobuscar())
bt_buscar.place(x=440, y= 210 )

bt_atualizar= tk.Button(janela, text= "Atualizar", font= "Arial 14", fg= "Black", bg= "#328EB8", border=2,command=lambda: botaoatualizar())
bt_atualizar.place(x=90, y= 440)


bt_adicionar= tk.Button(janela, text= "Listar Ordenado", font= "Arial 16", fg= "black", bg= "#679C21", border=2,command=lambda: selection_sort())
bt_adicionar.place(x=440, y=30)

bt_remover= tk.Button(janela, text="Remover", font= "Arial 16", fg= "Black", bg= "#AF3F37", border=2,command=lambda: apagarotime())
bt_remover.place(x=440,y=120)

bt_salvar= tk.Button(janela, text= "Salvar Dados", font= "Arial 14 ", fg= "Black", bg= "#51AF44",command=lambda: botaosalvar(id_entrada.get(), nometime_entrada.get(), nome_entrada.get(), nome2_entrada.get(), nome3_entrada.get()))
bt_salvar.place(x= 230, y=440)

bt_comparar = tk.Button(janela, text="Batalha", font="Arial 16", fg="white", bg="#8E44AD", 
                        border=2, command=lambda: botaocomparar())
bt_comparar.place(x=440, y=380)



janela.mainloop()