#mvc_app/view.py

class TodoView:
    def exibir_menu(self):
        print("\n---Gerenciador de Tarefas---")
        print("1. Adicionar Nova Tarefa")
        print("2. Listar Tarefas")
        print("3. Marcar tarefa como concluida")
        print("4. Sair")

    def get_input(self, prompt):
        return input(prompt)
    
    def exibir_tarefas(self, tarefas):
        if not tarefas:
            print("Nenhuma tarefa para exibir.")
            return
        
        print("\nLista de Tarefas:")

        for i, tarefa in enumerate(tarefas, start=1):
            status = "[X]" if tarefa.concluida else []
            print(f"{i}. {status} {tarefa.titulo}")

    def exibir_mensagem(self, mensagem):
        print(mensagem)