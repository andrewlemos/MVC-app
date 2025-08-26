#mvc_app/model.py

class Tarefa:
    def __init__(self, titulo, concluida=False):
        self.titulo = titulo
        self.concluida = concluida
    
class TodoList:
    def __init__(self):
        self.tarefas = []
    
    def adicionar_tarefa(self, titulo):
        nova_tarefa = Tarefa(titulo)
        self.tarefas.append(nova_tarefa)

    def marcar_como_concluida(self, indice):
        if 0 <= indice < len(self.tarefas):
            self.tarefas[indice].concluida = True
            return True
        return False
    
    def listar_tarefas(self):
        return self.tarefas