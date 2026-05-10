import random

opcoes = ["pedra", "papel", "tesoura"]

while True:

    print("\n=========== Jokenpô ===========")
    print("1 - Melhor de 1")
    print("2 - Melhor de 3")
    print("3 - Melhor de 5")
    print("4 - Sair")

    modo = input("Escolha uma opção: ").strip()

    if modo == "1":
        max_vitorias = 1

    elif modo == "2":
        max_vitorias = 2

    elif modo == "3":
        max_vitorias = 3

    elif modo == "4":
        print("Saindo do jogo...")
        break

    else:
        print("Opção inválida!")
        continue

    player_score = 0
    computer_score = 0

    while player_score < max_vitorias and computer_score < max_vitorias:

        computador = random.choice(opcoes)

        jogador = input(
            "\nSua vez! Escolha entre pedra, papel ou tesoura: "
        ).lower().strip()

        print(f"\nSeu adversário escolheu: {computador}")
        print(f"Você escolheu: {jogador}\n")

        if jogador not in opcoes:
            print("Escolha inválida!")
            continue

        if jogador == computador:
            print("Empate!")

        elif (
            (jogador == "pedra" and computador == "tesoura") or
            (jogador == "papel" and computador == "pedra") or
            (jogador == "tesoura" and computador == "papel")
        ):
            print("Você ganhou a rodada!")
            player_score += 1

        else:
            print("Computador venceu a rodada!")
            computer_score += 1

        print(f"\nPLACAR: Você {player_score} x {computer_score} Computador")

    if player_score > computer_score:
        print("\n Parabéns! Você venceu a partida!")

    else:
        print("\n Computador venceu a partida!")