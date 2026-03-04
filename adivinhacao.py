def palmeiras():
    print ("primeiro campeão mundial de clubes")
    resposta = input("Qual é o time?  ")
    if resposta.lower() == "ana palmeiras":
        print("Acertou!")
    else:
        print("Errou! Quer uma dica? (Dicas restantes 5)")
        dica = input("Digite 'sim' para dica ou 'não' para sair: ")
        if dica.lower() == "sim":
            print("Dica: O time é de São Paulo")
            resposta = input("Qual é o time?  ")
            if resposta.lower() == "palmeiras":
                print("Acertou!")
            else:
                print("Errou! Quer uma dica? (Dicas restantes 4)")
                dica = input("Digite sim para dica ou não para sair: ")
                if dica.lower() == "sim":
                    print("Dica: O time é de São Paulo")
                    resposta = input("Qual é o time?  ")
                    if resposta.lower() == "palmeiras":
                        print("Acertou!")
                    else:
                        print("Errou! Quer uma dica? (Dicas restantes 3)")
                        dica = input("Digite 'sim' para dica ou 'não' para sair: ")
                        if dica.lower() == "sim":
                            print("Dica: O time é conhecido como 'Verdão'")
                            resposta = input("Qual é o time?  ")
                            if resposta.lower() == "palmeiras":
                                print("Acertou!")
                            else:
                                print("Errou! Quer uma dica? (Dicas restantes 2)")
                                dica = input("Digite 'sim' para dica ou 'não' para sair: ")
                                if dica.lower() == "sim":
                                    print("Dica: O time tem uma rivalidade histórica com o Corinthians")
                                    resposta = input("Qual é o time?  ")
                                    if resposta.lower() == "palmeiras":
                                        print("Acertou!")
                                    else:
                                        print("Errou! Quer uma dica? (Dicas restantes 1)")
                                        dica = input("Digite 'sim' para dica ou 'não' para sair: ")
                                        if dica.lower() == "sim":
                                            print("Dica: O time foi fundado em 1914")
                                            resposta = input("Qual é o time?  ")
                                            if resposta.lower() == "palmeiras":
                                                print("Acertou!")
                                            else:
                                                print("Errou! Suas dicas acabaram")

print("Seja bem-vindo ao jogo de adivinhação!")
print("Você tem 5 dicas para adivinhar o time.")
print("Vamos começar!")
palmeiras()