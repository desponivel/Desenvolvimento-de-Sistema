
import unicodedata

def normalizar(texto):
    texto = texto.lower().strip()
    texto = unicodedata.normalize("NFD", texto)
    texto = "".join(
        caractere for caractere in texto
        if unicodedata.category(caractere) != "Mn"
    )
    return texto

perguntas = [
    "Qual planeta é conhecido como Planeta Vermelho?",
    "Qual é o maior planeta do Sistema Solar?",
    "Qual gás as plantas absorvem na fotossíntese?",
    "Quantos ossos tem, aproximadamente, o corpo humano adulto?",
    "Qual é o satélite natural da Terra?"
]

respostas = [
    "Marte",
    "Júpiter",
    "Dióxido de carbono",
    "206",
    "Lua"
]

pontos = 0

for i in range(5):
    resposta = input(perguntas[i] + " ")

    if normalizar(resposta) == normalizar(respostas[i]):
        print("Resposta correta!")
        pontos += 1
    else:
        print("Resposta incorreta!")

print("\nPontuação final:", pontos)

if pontos == 5:
    print("Excelente! Você acertou todas as perguntas!")
elif pontos >= 3:
    print("Muito bem! Você conhece bastante sobre ciências!")
else:
    print("Continue estudando! Você pode melhorar!")

print(f"Você acertou {pontos} de 5 perguntas.")
