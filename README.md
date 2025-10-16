# 📝 To-Do List CLI App e interfaces gráficas GUI (Gerenciador de Tarefas)

Estes foram 2 mini-projetos em Python que simula um aplicativo de lista de tarefas (*To-Do List*), um rodando diretamente no terminal (*CLI - Command Line Interface*) e outro usando uma interface simples (Feita por Tkinter e com auxílio de IA). O projeto foi desenvolvido para aplicar os fundamentos de **Algoritmos, Lógica de Programação e Orientação a Objetos (POO)** em Python.

## Funcionalidades

O aplicativo permite ao usuário gerenciar suas tarefas através de um menu simples:

1. **Adicionar Tarefa:** Cria e salva uma nova tarefa na lista.

2. **Listar Tarefas:** Exibe todas as tarefas com um status `[ ]` (pendente) ou `[x]` (concluída).

3. **Concluir Tarefa:** Marca uma tarefa existente como concluída.

4. **Remover Tarefa:** Exclui uma tarefa da lista.

5. **Sair:** Encerra o programa.

## Estrutura do Código e Conceitos Aprendidos

### 1. Orientação a Objetos com a Classe `Tarefa`

Em vez de usar apenas *strings* para as tarefas, o projeto utiliza uma classe para modelar cada item da lista:

* **Atributos:** `descricao` (string) e `concluida` (booleano, `True/False`).

* **Método `__str__`:** Usado para definir como o objeto deve ser exibido quando impresso, formatando o status `[x]` ou `[ ]` de forma automática.

### 2. Lógica de Programação Aplicada

* **Controle de Fluxo:** Uso do `while True` no `main_loop` para manter o menu ativo.

* **Manipulação de Listas:** Uso de `append()` para adicionar e `enumerate()` para listar as tarefas com índices numéricos.

* **Tratamento de Erros:** Uso de blocos `try-except` nas funções `concluir_tarefa` e `remover_tarefa` para garantir que o programa não quebre se o usuário digitar letras ou um número de índice inválido.

## Como Executar

1. Salve o código como `app.py`.

2. Abra seu terminal na pasta do projeto.

3. Execute:
`python app.py`

## Autor e Repositório

O código-fonte completo deste projeto está disponível em:
[Paulo Mello](https://github.com/paulomelloo/)
