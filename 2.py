# SISTEMA DE GERENCIAMENTO DE NOTAS
# Este dicionário guarda cada aluno e sua lista de notas.
# Exemplo: {"Ana": [8.0, 9.0], "Lucas": [6.5]}
alunos = {}

# O while True mantém o menu aparecendo até o usuário escolher sair.
while True:
    print("\n===== GERENCIAMENTO DE NOTAS =====")
    print("1 - Cadastrar aluno")
    print("2 - Adicionar nota")
    print("3 - Consultar alunos")
    print("4 - Calcular médias")
    print("5 - Sair")

    # input lê a opção digitada pelo usuário.
    opcao = input("Escolha uma opção: ")

    # CADASTRAR ALUNO
    if opcao == "1":
        nome = input("Digite o nome do aluno: ")

        # Verifica se o nome está vazio.
        if nome == "":
            print("O nome não pode ficar vazio.")

        # Verifica se já existe um aluno com esse nome no dicionário.
        elif nome in alunos:
            print("Esse aluno já está cadastrado.")

        # Se passou pelas verificações, cria uma lista vazia de notas.
        else:
            alunos[nome] = []
            print("Aluno cadastrado com sucesso!")

    # ADICIONAR NOTA
    elif opcao == "2":
        nome = input("Digite o nome do aluno: ")

        # Só permite adicionar nota a um aluno cadastrado.
        if nome not in alunos:
            print("Aluno não encontrado.")

        else:
            texto_nota = input("Digite a nota (de 0 a 10): ")

            # split separa o texto pelo ponto decimal.
            # Exemplo: "7.5" vira ["7", "5"].
            partes = texto_nota.split(".")

            # Começamos considerando que a nota é válida.
            # As verificações abaixo podem mudar esse valor para False.
            nota_valida = True

            # Uma nota pode ter no máximo um ponto decimal.
            # Se houver mais de um, o texto não representa um número válido.
            if len(partes) > 2:
                nota_valida = False

            # Verifica cada parte do número.
            for parte in partes:

                # Uma parte vazia indica que falta um número antes ou depois do ponto.
                # Exemplos inválidos: ".5" e "7."
                if parte == "":
                    nota_valida = False

                # Verifica caractere por caractere se há apenas algarismos.
                for caractere in parte:
                    if caractere < "0" or caractere > "9":
                        nota_valida = False

            # Converte o texto para número somente depois de verificar seu formato.
            if nota_valida:
                nota = float(texto_nota)

                # A nota precisa estar dentro do intervalo permitido.
                if nota >= 0 and nota <= 10:
                    alunos[nome].append(nota)
                    print("Nota adicionada com sucesso!")
                else:
                    print("A nota precisa estar entre 0 e 10.")
            else:
                print("Digite uma nota válida, como 7.5.")

    # CONSULTAR ALUNOS
    elif opcao == "3":

        # len conta quantos alunos existem no dicionário.
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            print("\nAlunos cadastrados:")

            # Percorre os nomes guardados no dicionário e mostra cada um.
            for nome in alunos:
                print("-", nome)

    # CALCULAR MÉDIAS
    elif opcao == "4":

        # Antes de percorrer os alunos, verifica se há alguém cadastrado.
        if len(alunos) == 0:
            print("Nenhum aluno cadastrado.")
        else:
            # Percorre cada aluno cadastrado.
            for nome in alunos:
                notas = alunos[nome]

                print("\nAluno:", nome)

                # Não dá para calcular a média se a lista de notas estiver vazia.
                if len(notas) == 0:
                    print("Ainda não possui notas.")
                else:
                    # Soma as notas uma por vez.
                    total = 0
                    for nota in notas:
                        total = total + nota

                    # A média é o total dividido pela quantidade de notas.
                    media = total / len(notas)

                    print("Notas:", notas)
                    print("Média:", round(media, 2))

                    # Compara a média com 7 para mostrar a situação do aluno.
                    if media >= 7:
                        print("Situação: Aprovado")
                    else:
                        print("Situação: Reprovado")

    # ENCERRAR PROGRAMA
    elif opcao == "5":
        print("Encerrando o programa...")
        break  # Interrompe o while True e encerra o menu.

    # Esta opção é executada se a pessoa digitar algo diferente de 1 a 5.
    else:
        print("Opção inválida! Escolha de 1 a 5.")