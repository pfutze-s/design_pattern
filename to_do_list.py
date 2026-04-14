class TarefaRepository:

    def __init__(self):
        self._tarefas = []
    
    def adicionar(self, tarefa):
        self._tarefas.append(tarefa)
    
    def concluir(self, tarefa):
        for t in self._tarefas:
            if t["tarefa"] == tarefa:
               t["status"] = "Concluída!"

    def tarefas_pendentes(self):
        for t in self._tarefas:
            if t["status"] == "Pendente":
                print(t)

lista_tarefas  = TarefaRepository()

lista_tarefas.adicionar({"tarefa": "Limpar a areia do gato", "status": "Pendente"})
lista_tarefas.adicionar({"tarefa": "Lavar a roupa", "status": "Pendente"})
lista_tarefas.adicionar({"tarefa": "Lavar a louça", "status": "Pendente"})

lista_tarefas.tarefas_pendentes()

lista_tarefas.concluir("Lavar a roupa")
print("Lavar a roupa: Concluído")

lista_tarefas.tarefas_pendentes()