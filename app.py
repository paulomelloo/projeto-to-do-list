# To-Do List CLI App
# Projeto: Simulador de lista de tarefas no terminal

class Tarefa:
    def __init__(self, descricao):
        self.descricao = descricao
        self.concluida = False

    def __str__(self):
        status = "[x]" if self.concluida else "[ ]"
        return f"{status} {self.descricao}"

tarefas = []

def adicionar_tarefa():
    desc = input("Digite a descrição da tarefa: ").strip()
    if desc:
        tarefas.append(Tarefa(desc))
        print("Tarefa adicionada!")
    else:
        print("Descrição não pode ser vazia.")

def listar_tarefas():
    if not tarefas:
        print("Nenhuma tarefa cadastrada.")
    else:
        print("\nLista de Tarefas:")
        for idx, tarefa in enumerate(tarefas, 1):
            print(f"{idx}. {tarefa}")

def concluir_tarefa():
    listar_tarefas()
    if not tarefas:
        return
    try:
        idx = int(input("Digite o número da tarefa para marcar como concluída: "))
        if 1 <= idx <= len(tarefas):
            tarefas[idx-1].concluida = True
            print("Tarefa marcada como concluída!")
        else:
            print("Número inválido.")
    except ValueError:
        print("Entrada inválida.")

def remover_tarefa():
    listar_tarefas()
    if not tarefas:
        return
    try:
        idx = int(input("Digite o número da tarefa para remover: "))
        if 1 <= idx <= len(tarefas):
            removida = tarefas.pop(idx-1)
            print(f"Tarefa removida: {removida.descricao}")
        else:
            print("Número inválido.")
    except ValueError:
        print("Entrada inválida.")

def main_loop():
    while True:
        print("\n--- MENU TO-DO LIST ---")
        print("1. Adicionar tarefa")
        print("2. Listar tarefas")
        print("3. Concluir tarefa")
        print("4. Remover tarefa")
        print("5. Sair")
        opcao = input("Escolha uma opção: ")
        if opcao == '1':
            adicionar_tarefa()
        elif opcao == '2':
            listar_tarefas()
        elif opcao == '3':
            concluir_tarefa()
        elif opcao == '4':
            remover_tarefa()
        elif opcao == '5':
            print("Saindo...")
            break
        else:
            print("Opção inválida. Tente novamente.")

if __name__ == "__main__":
    main_loop()
