candidatos = {
    1: "Messi",
    2: "Neymar",
    3: "Suarez",
    4: "Iniesta",
}

votos_candidato = {1: 0, 2: 0, 3: 0, 4: 0}
votos_nulos = 0
votos_branco = 0
total_votos = 0

print("=== SISTEMA DE VOTAÇÃO ===")
print("1 - Messi")
print("2 - Neymar")
print("3 - Suarez")
print("4 - Iniesta")
print("5 - Nulo")
print("6 - Branco")
print("Digite 0 para encerrar a votação.\n")

while True:
    voto = int(input("Digite o código do voto: "))

    if voto == 0:
        break

    if voto in votos_candidato:
        votos_candidato[voto] += 1
    elif voto == 5:
        votos_nulos += 1
    elif voto == 6:
        votos_branco += 1
    else:
        print("Código inválido! Tente novamente.")
        continue

    total_votos += 1

if total_votos > 0:
    perc_nulos = (votos_nulos / total_votos) * 100
    perc_branco = (votos_branco / total_votos) * 100
else:
    perc_nulos = perc_branco = 0

vencedor_codigo = max(votos_candidato, key=votos_candidato.get)
vencedor_nome = candidatos[vencedor_codigo]

print("\n=== RESULTADOS DA ELEIÇÃO ===")

for cod, nome in candidatos.items():
    print(f"{nome}: {votos_candidato[cod]} votos")

print(f"\nVotos Nulos: {votos_nulos}")
print(f"Votos em Branco: {votos_branco}")

print(f"\nPercentual de Nulos: {perc_nulos:.2f}%")
print(f"Percentual de Brancos: {perc_branco:.2f}%")

print(f"\nVENCEDOR DA ELEIÇÃO: {vencedor_nome}")
