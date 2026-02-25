import random
import time

print("ola bem vinda/o ao nosso dicionario")

print("----------------------------------------------------")

dicionario = {
    "att": "Ata",
    "mn": "mano",
    "vc": "você",
    "STALKEAR": "investigar a vida de alguém online",
    "CRINGE": "algo vergonhoso ou constrangedor",
    "VDD": "abreviação da palavra verdade",
    "BISCOITAR": "postar algo apenas para chamar a atenção",
    "HATER": "pessoa que está constantemente criticando os outros",
    "VLW": "abreviação da palavra valeu",
}

palavras = input("você gostaria de ver o dicionario - respona com sim ou não").lower()

if palavras == "sim":
    print("Otimo ja estamos gerando o dicionario")
    print("---------------------------------------------------------")
    time.sleep(3)
    for chave, valor in dicionario.items():
      print(f"{chave} -> {valor}")

elif palavras == "não" or palavras == "nao":
    print("Que pena talvez na proxima🦆")
else:
  print("sinto muito mas sua resposta não foi valida, digite sim ou não")
