from collections import deque

# FILA FIFO DE ASTRONAUTAS

fila_astronautas = deque()

# FUNÇÃO PARA ADICIONAR ASTRONAUTA

def adicionar_astronauta(nome, dias_marte):

    astronauta = {

        "nome": nome,
        "dias_marte": dias_marte
    }

    fila_astronautas.append(astronauta)

# DADOS MOCADOS (30 ASTRONAUTAS)

adicionar_astronauta("Gabriel", 350)
adicionar_astronauta("Ana", 120)
adicionar_astronauta("Carlos", 410)
adicionar_astronauta("Julia", 200)
adicionar_astronauta("Marcos", 320)
adicionar_astronauta("Fernanda", 150)
adicionar_astronauta("Pedro", 380)
adicionar_astronauta("Amanda", 280)
adicionar_astronauta("Lucas", 340)
adicionar_astronauta("Beatriz", 100)

adicionar_astronauta("João", 365)
adicionar_astronauta("Rafaela", 140)
adicionar_astronauta("Thiago", 390)
adicionar_astronauta("Larissa", 170)
adicionar_astronauta("Felipe", 310)
adicionar_astronauta("Camila", 130)
adicionar_astronauta("Ricardo", 900)
adicionar_astronauta("Patricia", 220)
adicionar_astronauta("Eduardo", 330)
adicionar_astronauta("Vanessa", 160)

adicionar_astronauta("Bruno", 360)
adicionar_astronauta("Carolina", 190)
adicionar_astronauta("Mateus", 405)
adicionar_astronauta("Aline", 210)
adicionar_astronauta("Gustavo", 300)
adicionar_astronauta("Natália", 145)
adicionar_astronauta("Leonardo", 375)
adicionar_astronauta("Isabela", 250)
adicionar_astronauta("Renato", 340)
adicionar_astronauta("Marina", 180)

# FUNÇÃO PARA MOSTRAR FILA

def mostrar_astronautas():

    print("\n===== FILA DE ASTRONAUTAS =====\n")

    for astronauta in fila_astronautas:

        print(
            "Nome:", astronauta["nome"],
            "| Dias em Marte:", astronauta["dias_marte"]
        )

# FUNÇÃO FIFO (First in First Of)  DE RETORNO
# PRIMEIRO QUE ENTROU -> PRIMEIRO QUE SAI


def retornar_astronauta():

    astronauta_retorno = None

    # Procura quem está há mais tempo
    for astronauta in fila_astronautas:

        if astronauta_retorno is None:

            astronauta_retorno = astronauta

        elif astronauta["dias_marte"] > astronauta_retorno["dias_marte"]:

            astronauta_retorno = astronauta

    # Remove da fila
    fila_astronautas.remove(
        astronauta_retorno
    )

    print("\n===== RETORNO PARA TERRA =====\n")

    print(
        astronauta_retorno["nome"],
        "foi enviado de volta para a Terra."
    )

    print(
        "Dias em Marte:",
        astronauta_retorno["dias_marte"]
    )

    # Pergunta substituto
    novo_nome = input(
        "\nQuem irá substituir o astronauta? "
    )

    # Novo astronauta entra na fila
    adicionar_astronauta(
        novo_nome,
        0
    )

    print(
        "\n",
        novo_nome,
        "foi enviado para Marte."
    )

# MENU PRINCIPAL


opcao = -1

while opcao != 0:

    print("\n========= ARES RETURN SYSTEM =========")
    print("1 - Ver astronautas")
    print("2 - Retornar astronauta")
    print("0 - Encerrar")

    opcao = int(input("\nEscolha uma opção: "))

    # MOSTRAR FILA

    if opcao == 1:

        mostrar_astronautas()

    # RETORNAR ASTRONAUTA

    elif opcao == 2:

        retornar_astronauta()

    # ENCERRAR


    elif opcao == 0:

        print("\nSistema encerrado.")

    else:

        print("\nOpção inválida.")
