# TODO  SISTEMA DE GERENCIAMENTO DE NOTAS
# TODO  Listas para armazenar os dados
alunos = []
notas = []

# TODO Menu principal
while True:

    print("\n===== GERENCIAMENTO DE NOTAS =====")
    print("1 - Cadastrar aluno")
    print("2 - Adicionar notas")
    print("3 - Consultar alunos")
    print("4 - Calcular médias")
    print("5 - Sair")

    opcao = input("Escolha uma opção: ")

    # Cadastro de alunos
    if opcao == "1":

        nome = input("Digite o nome do aluno: ")

        alunos.append(nome)
        notas.append([])
        print("Aluno cadastrado com sucesso!")

    # Adicionar notas
    elif opcao == "2":

        nome = input("Digite o nome do aluno: ")

        if nome in alunos:

            indice = alunos.index(nome)
            nota = float(input("Digite a nota: "))

            notas[indice].append(nota)

            print("Nota adicionada com sucesso!")

        else:
            print("Aluno não encontrado!")

    # Consultar alunos
    elif opcao == "3":

        for aluno in alunos:
            print(f"Aluno cadastrado: {aluno}")

    # Calcular médias
    elif opcao == "4":

        for i in range(len(alunos)):

            if len(notas[i]) > 0:

                media = sum(notas[i]) / len(notas[i])

                print("\nAluno:", alunos[i])
                print("Média:", round(media, 2))

                if media >= 7:
                    print("Situação: Aprovado")
                else:
                    print("Situação: Reprovado")

            else:
                print(f"O aluno, {aluno}, ainda não possui notas.")

    # Encerrar programa
    elif opcao == "5":

        print("Encerrando o programa...")
        break

    else:
        print("Opção inválida!")
