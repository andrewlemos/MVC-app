# mvc_app/controller.py

from model import TodoList
from view import TodoView

class TodoController:
    def __init__(self):
        self.model = TodoList()
        self.view = TodoView()
    
    def run(self):
        while True:
            self.view.exibir_menu()
            escolha = self.view.get_input("Escolha uma opção: ")

            if escolha == "1":
                titulo = self.view.get_input("Digite o titulo da nova tarefa:")
                self.model.adicionar_tarefa(titulo)
                self.view.exibir_mensagem("Tarefa adicionada com sucesso!")

            elif escolha == "2":
                tarefas = self.model.listar_tarefas()
                self.view.exibir_tarefas(tarefas)

            elif escolha == "3":
                try:
                    indice_str = self.view.get_input("Digite o número da tarefa a ser concluida:")
                    indice = int(indice_str) - 1

                    if self.model.marcar_como_concluida(indice):
                        self.view.exibir_mensagem("Tarefa marcada como concluida!")
                    else:
                        self.view.exibir_mensagem("Indice inválido. Tente novamente.")

                except ValueError:
                    self.view.exibir_mensagem("Entrada inválida. Digite um número.")

            elif escolha == "4":
                self.view.exibir_mensagem("Saindo do programa...")
                break
            else:
                self.view.exibir_mensagem("Opção inválida. Tente novamente.")