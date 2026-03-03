import random

def jogar():
    print("-" * 30)
    print("🌟 BEM-VINDO AO DESAFIO 1-100 🌟")
    print("-" * 30)

    # REQUISITO BÔNUS: Seleção de Dificuldade
    print("Escolha a dificuldade:")
    print("1 - Fácil (10 tentativas)")
    print("2 - Normal (6 tentativas)")
    print("3 - Difícil (4 tentativas)")
    
    escolha = input("Opção: ")
    if escolha == '1': total_tentativas = 10
    elif escolha == '3': total_tentativas = 4
    else: total_tentativas = 6 # Padrão Normal

    numero_secreto = random.randint(1, 100)
    tentativas_feitas = []
    acertou = False
    
    # REQUISITO BÔNUS: Sistema de Pontuação
    pontos = 100

    for i in range(1, total_tentativas + 1):
        print(f"\n--- Tentativa {i} de {total_tentativas} ---")
        print(f"Pontuação atual: {pontos}")

        # VALIDAÇÃO DE ENTRADA
        try:
            chute = int(input("Digite um número entre 1 e 100: "))
            
            if chute < 1 or chute > 100:
                print("⚠️ Epa! O número deve estar entre 1 e 100. Tente novamente.")
                # Opcional: não descontar tentativa se o número for fora do intervalo
                continue
        except ValueError:
            print("❌ Erro: Por favor, digite apenas NÚMEROS inteiros.")
            continue

        tentativas_feitas.append(chute)

        # LÓGICA DE VITÓRIA
        if chute == numero_secreto:
            print(f"\n🏆 PARABÉNS! Você acertou em {i} tentativas!")
            print(f"Seu histórico de chutes: {tentativas_feitas}")
            print(f"Pontuação final: {pontos}")
            acertou = True
            break
        
        # REQUISITO OBRIGATÓRIO: Dicas de Maior/Menor
        if chute < numero_secreto:
            dica_base = "MAIOR"
        else:
            dica_base = "MENOR"

        # REQUISITO BÔNUS: Dica Quente/Frio (Cálculo de distância)
        distancia = abs(chute - numero_secreto)
        if distancia <= 5: clima = "PEGANDO FOGO 🔥"
        elif distancia <= 10: clima = "Quente 😅"
        elif distancia <= 20: clima = "Morno 🙂"
        else: clima = "Frio 🥶"

        print(f"DICA: O número secreto é {dica_base} que {chute}.")
        print(f"STATUS: Você está {clima}")
        
        pontos -= 15 # Perde pontos por erro

    if not acertou:
        print("\n" + "x" * 30)
        print(f"FIM DE JOGO! Suas chances acabaram.")
        print(f"O número era: {numero_secreto}")
        print(f"Seu histórico: {tentativas_feitas}")
        print("x" * 30)

# REQUISITO BÔNUS: Jogar Novamente
while True:
    jogar()
    de_novo = input("\nQuer jogar novamente? (S/N): ").upper()
    if de_novo != 'S':
        print("Valeu por jogar! Até a próxima.")
        break

# Este código foi gerado seguindo os requisitos de Desenvolvimento de Sistemas.