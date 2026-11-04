import os

# ==========================================
# PAPELARIA PONTO CERTO
# ==========================================

PASTA_PROGRAMA = os.path.dirname(os.path.abspath(__file__))
ARQUIVO_VENDAS = os.path.join(PASTA_PROGRAMA, "vendas.csv")

# ==========================================
# RANKING DE DESEMPENHO
# ==========================================

def calcular_media_vendas(nome_produto):
    return float(nome_produto) * 1.5

def classificar_desempenho(media):
    if media >= 30.0:
        return "Alto"
    elif media >= 10.0:
        return "Médio"
    else:
        return "Baixo"

# ==========================================
# MENU
# ==========================================

def mostrar_menu(qtd_produtos):
    print("\n--- PAPELARIA PONTO CERTO ---")
    print(f"Produtos cadastrados: {qtd_produtos}")
    print("1 - Cadastrar produto")
    print("2 - Consultar produto")
    print("3 - Consultar Ranking de Desempenho")
    print("4 - Registrar venda")
    print("5 - Cancelar venda")
    print("0 - Sair")

# ==========================================
# CADASTRAR PRODUTO
# ==========================================

def cadastrar_produto(produtos):
    nome = input("Nome do produto: ")

    preco_valido = False

    while not preco_valido:
        try:
            preco = float(input("Preço do produto (maior que zero): "))

            if preco > 0:
                preco_valido = True
            else:
                print("Preço inválido. Digite um valor maior que zero.")

        except ValueError:
            print("Por favor, insira um número válido para o preço.")

    produtos.append((nome, preco))
    print("Produto cadastrado com sucesso!")

# ==========================================
# CONSULTAR PRODUTO
# ==========================================

def consultar_produto(produtos):
    nome_busca = input("Digite o nome do produto: ")
    encontrado = False

    for produto in produtos:
        if produto[0].lower() == nome_busca.lower():
            print(f"Produto encontrado: {produto[0]} - R$ {produto[1]:.2f}")
            encontrado = True

    if not encontrado:
        print("Produto não encontrado.")

# ==========================================
# GERAR RANKING
# ==========================================

def processar_e_gerar_ranking(produtos):
    if not produtos:
        print("\nNenhum produto cadastrado para gerar o ranking.")
        return

    resultados = []

    for prod in produtos:
        nome = prod[0]
        preco = prod[1]

        media = calcular_media_vendas(preco)
        desempenho = classificar_desempenho(media)

        resultados.append([nome, media, desempenho])

    resultados.sort(key=lambda item: item[1], reverse=True)

    print("\n=====================================")
    print("       RANKING DE DESEMPENHO")
    print("=====================================")

    for i, item in enumerate(resultados, start=1):
        print(f"{i}. {item[0]} - {item[1]:.1f} - {item[2]}")

    with open(os.path.join(PASTA_PROGRAMA, "ranking.txt"), "w", encoding="utf-8") as arquivo:
        for i, item in enumerate(resultados, start=1):
            arquivo.write(f"{i};{item[0]};{item[1]:.1f};{item[2]}\n")

    print("Ranking atualizado e salvo com sucesso!")


# ==========================================
# SALVAR VENDAS
# ==========================================

def salvar_vendas(vendas):
    with open(ARQUIVO_VENDAS, "w", encoding="utf-8") as arquivo:
        for venda in vendas:
            arquivo.write(
                f"{venda[0]};{venda[1]};{venda[2]};{venda[3]}\n"
            )


# ==========================================
# CARREGAR VENDAS
# ==========================================

def carregar_vendas():
    vendas = []

    try:
        with open(ARQUIVO_VENDAS, "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                dados = linha.strip().split(";")

                if len(dados) == 4:
                    numero = int(dados[0])
                    produto = dados[1]
                    quantidade = int(dados[2])
                    total = float(dados[3])

                    vendas.append([numero, produto, quantidade, total])

    except FileNotFoundError:
        print("Arquivo de vendas não encontrado. Criando novo registro.")

    return vendas


# ==========================================
# REGISTRAR VENDA
# ==========================================

def registrar_venda(produtos, vendas):

    if not produtos:
        print("Não existem produtos cadastrados.")
        return

    nome = input("Digite o nome do produto vendido: ")

    produto_encontrado = None

    for produto in produtos:
        if produto[0].lower() == nome.lower():
            produto_encontrado = produto
            break

    if produto_encontrado is None:
        print("Produto não encontrado.")
        return

    try:
        quantidade = int(input("Digite a quantidade vendida: "))

        if quantidade <= 0:
            print("Quantidade inválida.")
            return

    except ValueError:
        print("Digite uma quantidade numérica válida.")
        return

    total = produto_encontrado[1] * quantidade

    numero = 1

    if vendas:
        numero = vendas[-1][0] + 1

    venda = [numero, produto_encontrado[0], quantidade, total]

    vendas.append(venda)

    salvar_vendas(vendas)

    print("\nVenda registrada com sucesso!")
    print(f"Número da venda: {numero}")
    print(f"Produto: {produto_encontrado[0]}")
    print(f"Quantidade: {quantidade}")
    print(f"Total: R$ {total:.2f}")


# ==========================================
# CANCELAR VENDA
# ==========================================

def cancelar_venda(vendas):

    if not vendas:
        print("Não existem vendas registradas.")
        return

    print("\n--- VENDAS REGISTRADAS ---")

    for venda in vendas:
        print(
            f"Venda {venda[0]} - {venda[1]} - "
            f"Quantidade: {venda[2]} - Total: R$ {venda[3]:.2f}"
        )

    try:
        numero = int(input("\nDigite o número da venda que deseja cancelar: "))

    except ValueError:
        print("Digite um número válido.")
        return

    venda_encontrada = None

    for venda in vendas:
        if venda[0] == numero:
            venda_encontrada = venda
            break

    if venda_encontrada is None:
        print("Venda não encontrada.")
        return

    confirmacao = input("Deseja realmente cancelar essa venda? (s/n): ")

    if confirmacao.strip().lower() == "s":
        vendas.remove(venda_encontrada)

        salvar_vendas(vendas)

        print("Venda cancelada com sucesso!")

    else:
        print("Cancelamento não realizado.")


# ==========================================
# INÍCIO DO PROGRAMA
# ==========================================

produtos = []

vendas = carregar_vendas()

continuar = True

while continuar:

    mostrar_menu(len(produtos))

    opcao = input("Escolha uma opção: ").strip()

    if opcao == "1":
        cadastrar_produto(produtos)

    elif opcao == "2":
        consultar_produto(produtos)

    elif opcao == "3":
        processar_e_gerar_ranking(produtos)

    elif opcao == "4":
        registrar_venda(produtos, vendas)

    elif opcao == "5":
        cancelar_venda(vendas)

    elif opcao == "0":
        continuar = False
        print("Encerrando o sistema...")

    else:
        print("Opção inválida.")
