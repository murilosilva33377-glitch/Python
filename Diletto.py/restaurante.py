import os
import json
import time
from datetime import datetime

# Senha de administrador para acessar o menu de administração
SENHA_ADMIN = "admin123"

# Nomes dos arquivos para armazenar os dados
ARQUIVO_JSON = 'banco_de_dados.json'
ARQUIVO_DADOS = 'comandas.txt'

proximo_id = 1
produtos = []
misturas_do_dia = []

def limpar_tela():
    os.system('cls' if os.name == 'nt' else 'clear')

def pausa():
    input("\nPressione Enter para continuar...")

def obter_data_hora():
    return datetime.now().strftime("%d/%m/%Y %H:%M")

def menu(perfil):
    limpar_tela()
    data_hoje = datetime.now().strftime("%d/%m/%Y")
    print("=" * 60)
    print(f"=== DILETTO SABOR E BOM GOSTO ({data_hoje}) - {perfil.capitalize()} ===")
    print("=" * 60)
    if perfil == "cliente":
        print('''
1 - Ver cardápio / Fazer pedido
2 - Consultar meus pedidos
3 - Pagar pedido
4 - Fazer Logout (Mudar de Perfil)
0 - Sair do Sistema''')
    else:
        print('''
1 - Configurar misturas do dia
2 - Adicionar marmita ao cardápio
3 - Adicionar bebida ao cardápio (ex: Coca Lata)
4 - Editar/Remover produto do cardápio
5 - Consultar comandas
6 - Alterar status de uma comanda
7 - Fazer Logout (Mudar de Perfil)
0 - Sair do Sistema''')
    print("=" * 60)

def adicionar_produto(tipo="marmita"):
    global proximo_id
    limpar_tela()
    
    if tipo == "bebida":
        print("=== ADICIONAR BEBIDA AO CARDÁPIO ===\n")
        nome = input("Nome da bebida (ex: Coca-Cola Lata, Guaraná 2L, Suco): ").strip()
        eh_marmita = False
    else:
        print("=== ADICIONAR MARMITA AO CARDÁPIO ===\n")
        nome = input("Tamanho/Nome da marmita (ex: Marmita P, Marmita M, Marmita G): ").strip()
        eh_marmita = True

    while not nome:
        print("O nome não pode ser vazio.")
        nome = input("Digite o nome: ").strip()

    while True:
        try:
            preco = float(input("Preço (R$): ").replace(',', '.'))
            if preco <= 0:
                print("O preço deve ser maior que zero.")
                continue
            break
        except ValueError:
            print("Digite um valor numérico válido.")

    while True:
        try:
            quantidade = int(input("Quantidade disponível em estoque: "))
            if quantidade < 0:
                print("A quantidade não pode ser negativa.")
                continue
            break
        except ValueError:
            print("Digite um número inteiro válido.")

    novo_produto = {
        "id": proximo_id,
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade,
        "eh_marmita": eh_marmita
    }
    
    produtos.append(novo_produto)
    proximo_id += 1
    salvar_dados()
    print(f"\n'{nome}' (R$ {preco:.2f}) adicionado com sucesso!")
    pausa()


# ==========================================
# FUNÇÕES DE ARQUIVOS (JSON E TXT)
# ==========================================

def carregar_dados_comandas():
    pedidos = []
    if os.path.exists(ARQUIVO_DADOS):
        with open(ARQUIVO_DADOS, 'r', encoding='utf-8') as f:
            for linha in f:
                linha = linha.strip()
                if linha and "|" in linha:
                    partes = linha.split("|")
                    if len(partes) == 5:
                        data_hora, nome, pedido, preco, status = partes
                        pedidos.append({
                            "data_hora": data_hora,
                            "nome": nome,
                            "pedido": pedido,
                            "preco": float(preco),
                            "status": status
                        })
    return pedidos

def salvar_dados_comandas(pedidos):
    with open(ARQUIVO_DADOS, 'w', encoding='utf-8') as f:
        for reg in pedidos:
            f.write(f"{reg['data_hora']}|{reg['nome']}|{reg['pedido']}|{reg['preco']:.2f}|{reg['status']}\n")

def carregar_dados():
    global produtos, proximo_id, misturas_do_dia
    if os.path.exists(ARQUIVO_JSON):
        try:
            with open(ARQUIVO_JSON, 'r', encoding='utf-8') as f:
                dados = json.load(f)
                produtos = dados.get("produtos", [])
                proximo_id = dados.get("proximo_id", 1)
                misturas_do_dia = dados.get("misturas_do_dia", [])
        except Exception:
            print("Erro ao ler o arquivo de dados. Iniciando sistema vazio.")
            produtos = []
            proximo_id = 1
            misturas_do_dia = []

def salvar_dados():
    try:
        dados = {
            "produtos": produtos,
            "proximo_id": proximo_id,
            "misturas_do_dia": misturas_do_dia
        }
        with open(ARQUIVO_JSON, 'w', encoding='utf-8') as f:
            json.dump(dados, f, indent=4, ensure_ascii=False)
    except Exception as e:
        print(f"Erro ao salvar os dados: {e}")

# ==========================================
# FUNÇÕES DO ADMINISTRADOR
# ==========================================

def configurar_misturas():
    global misturas_do_dia
    limpar_tela()
    print("=== CONFIGURAR MISTURAS DO DIA ===\n")
    
    if misturas_do_dia:
        print("Misturas atuais cadastradas:")
        for i, m in enumerate(misturas_do_dia, 1):
            print(f"  {i}. {m}")
        print("\nDeseja substituir as misturas de hoje? (S/N)")
        if input("Opção: ").strip().upper() != "S":
            return

    novas_misturas = []
    print("\nDigite as opções de mistura de hoje (deixe em branco e aperte Enter para finalizar):")
    while True:
        mistura = input(f"Mistura {len(novas_misturas) + 1}: ").strip()
        if not mistura:
            if not novas_misturas:
                print("Cadastre pelo menos uma mistura!")
                continue
            break
        novas_misturas.append(mistura)

    misturas_do_dia = novas_misturas
    salvar_dados()
    print("\nMisturas do dia atualizadas com sucesso!")
    pausa()

def adicionar_produto():
    global proximo_id
    limpar_tela()
    print("=== ADICIONAR PRODUTO AO CARDÁPIO ===\n")
    
    nome = input("Nome do produto (ex: Marmita P, Marmita G, Coca-Cola): ").strip()
    while not nome:
        print("O nome do produto não pode ser vazio.")
        nome = input("Nome do produto: ").strip()

    eh_marmita = input("Este item precisa escolher mistura? (S/N): ").strip().upper() == "S"

    while True:
        try:
            preco = float(input("Preço do produto (R$): ").replace(',', '.'))
            if preco <= 0:
                print("O preço deve ser maior que zero.")
                continue
            break
        except ValueError:
            print("Digite um valor numérico válido.")

    while True:
        try:
            quantidade = int(input("Quantidade disponível hoje: "))
            if quantidade < 0:
                print("A quantidade não pode ser negativa.")
                continue
            break
        except ValueError:
            print("Digite um número inteiro válido.")

    novo_produto = {
        "id": proximo_id,
        "nome": nome,
        "preco": preco,
        "quantidade": quantidade,
        "eh_marmita": eh_marmita
    }
    
    produtos.append(novo_produto)
    proximo_id += 1
    salvar_dados()
    print(f"\nProduto '{nome}' adicionado ao cardápio com sucesso!")
    pausa()

def gerenciar_produtos():
    limpar_tela()
    print("=== GERENCIAR CARDÁPIO ===\n")
    if not listar_cardapio(mostrar_misturas=False):
        pausa()
        return

    try:
        id_alvo = int(input("\nDigite o ID do produto para alterar preço/estoque ou remover (0 para voltar): "))
        if id_alvo == 0:
            return
        
        produto = next((p for p in produtos if p["id"] == id_alvo), None)
        if not produto:
            print("Produto não encontrado.")
            pausa()
            return

        print(f"\nSelecionado: {produto['nome']} (R$ {produto['preco']:.2f} | Estoque: {produto['quantidade']})")
        print("1 - Atualizar Preço e Estoque")
        print("2 - Remover Produto do Cardápio")
        acao = input("Escolha: ").strip()

        if acao == "1":
            novo_preco = float(input("Novo preço (R$): ").replace(',', '.'))
            nova_qtd = int(input("Nova quantidade em estoque: "))
            produto['preco'] = novo_preco
            produto['quantidade'] = nova_qtd
            salvar_dados()
            print("Produto atualizado!")
        elif acao == "2":
            produtos.remove(produto)
            salvar_dados()
            print("Produto removido!")
        else:
            print("Opção inválida.")
    except ValueError:
        print("Entrada inválida.")
    pausa()

def listar_cardapio(mostrar_misturas=True):
    if mostrar_misturas:
        print("*" * 40)
        print("       MISTURAS DISPONÍVEIS HOJE")
        print("*" * 40)
        if not misturas_do_dia:
            print("  (Nenhuma mistura cadastrada pelo restaurante hoje)")
        else:
            for i, m in enumerate(misturas_do_dia, 1):
                print(f"  [{i}] {m}")
        print("*" * 40 + "\n")

    print("--- TAMANHOS DE MARMITA E BEBIDAS ---")
    if not produtos:
        print("Nenhum produto cadastrado no cardápio hoje.")
        return False
    
    for p in produtos:
        estoque = f"{p['quantidade']} un." if p['quantidade'] > 0 else "ESGOTADO"
        print(f"ID: {p['id']} | {p['nome']} - R$ {p['preco']:.2f} ({estoque})")
    print("-" * 37)
    return True

def alterar_status_pedido():
    limpar_tela()
    print("=== ALTERAR STATUS DE COMANDA ===\n")
    pedidos = carregar_dados_comandas()
    
    if not pedidos:
        print("Nenhuma comanda registrada no momento.")
        pausa()
        return

    for i, p in enumerate(pedidos, 1):
        print(f"[{i}] {p['data_hora']} | Cliente: {p['nome']} | Pedido: {p['pedido']} | Total: R$ {p['preco']:.2f} | Status: {p['status']}")

    try:
        escolha = int(input("\nDigite o número da comanda que deseja alterar (0 para cancelar): "))
        if escolha == 0:
            return
        if 1 <= escolha <= len(pedidos):
            print("\nEscolha o novo status:")
            print("1 - Em preparo")
            print("2 - Saiu para entrega / Pronto")
            print("3 - Pago / Concluído")
            op_status = input("Opção: ").strip()
            
            mapa_status = {
                "1": "Em preparo",
                "2": "Pronto / Em entrega",
                "3": "Pago / Concluído"
            }
            
            if op_status in mapa_status:
                pedidos[escolha - 1]['status'] = mapa_status[op_status]
                salvar_dados_comandas(pedidos)
                print("\nStatus da comanda atualizado com sucesso!")
            else:
                print("\nOpção de status inválida.")
        else:
            print("\nComanda não encontrada.")
    except ValueError:
        print("\nEntrada inválida.")
    pausa()

# ==========================================
# FUNÇÕES DO CLIENTE E CONSULTAS
# ==========================================


def fazer_pedido():
    limpar_tela()
    print("=== FAZER NOVO PEDIDO ===\n")
    if not listar_cardapio(mostrar_misturas=True):
        pausa()
        return

    nome_cliente = input("\nDigite seu nome: ").strip()
    while not nome_cliente:
        nome_cliente = input("Por favor, digite seu nome: ").strip()

    itens_comprados = []
    valor_total = 0.0

    while True:
        try:
            id_escolhido = int(input("\nDigite o ID do produto desejado (0 para finalizar pedido): "))
            if id_escolhido == 0:
                break

            produto_encontrado = next((p for p in produtos if p["id"] == id_escolhido), None)

            if not produto_encontrado:
                print("ID de produto não encontrado.")
                continue

            if produto_encontrado["quantidade"] <= 0:
                print("Desculpe, este produto está esgotado hoje!")
                continue

            qtd = int(input(f"Quantas unidades de '{produto_encontrado['nome']}'? "))
            if qtd <= 0:
                print("Quantidade deve ser maior que zero.")
                continue
            if qtd > produto_encontrado["quantidade"]:
                print(f"Estoque insuficiente. Temos apenas {produto_encontrado['quantidade']} unidades.")
                continue

            # Se for marmita e houver misturas cadastradas, pede para escolher a mistura
            detalhe_mistura = ""
            if produto_encontrado.get("eh_marmita") and misturas_do_dia:
                print("\nEscolha a mistura para esta marmita:")
                for idx, m in enumerate(misturas_do_dia, 1):
                    print(f"  {idx} - {m}")
                while True:
                    try:
                        op_m = int(input("Número da mistura: "))
                        if 1 <= op_m <= len(misturas_do_dia):
                            detalhe_mistura = f" ({misturas_do_dia[op_m - 1]})"
                            break
                        else:
                            print("Número de mistura inválido.")
                    except ValueError:
                        print("Digite apenas o número da mistura.")

            produto_encontrado["quantidade"] -= qtd
            subtotal = produto_encontrado["preco"] * qtd
            valor_total += subtotal
            descricao_item = f"{qtd}x {produto_encontrado['nome']}{detalhe_mistura}"
            itens_comprados.append(descricao_item)
            print(f"Adicionado: {descricao_item} - R$ {subtotal:.2f}")

        except ValueError:
            print("Por favor, digite apenas números.")

    if itens_comprados:
        salvar_dados()
        pedidos = carregar_dados_comandas()
        resumo_pedido = ", ".join(itens_comprados)
        data_atual = obter_data_hora()
        pedidos.append({
            "data_hora": data_atual,
            "nome": nome_cliente,
            "pedido": resumo_pedido,
            "preco": valor_total,
            "status": "Aguardando Pagamento"
        })
        salvar_dados_comandas(pedidos)
        print("\n" + "=" * 45)
        print("          COMANDA GERADA COM SUCESSO")
        print("=" * 45)
        print(f"Data/Hora : {data_atual}")
        print(f"Cliente   : {nome_cliente}")
        print(f"Itens     : {resumo_pedido}")
        print(f"Total     : R$ {valor_total:.2f}")
        print("=" * 45)
    else:
        print("\nNenhum item foi adicionado. Pedido cancelado.")
    pausa()

def consultar_pedidos(perfil):
    limpar_tela()
    print("=== CONSULTA DE COMANDAS ===\n")
    pedidos = carregar_dados_comandas()

    if not pedidos:
        print("Nenhuma comanda cadastrada.")
        pausa()
        return

    if perfil == "cliente":
        busca = input("Digite seu nome para buscar suas comandas: ").strip().lower()
        encontrados = [p for p in pedidos if busca in p['nome'].lower()]
        if not encontrados:
            print("Nenhuma comanda encontrada para este nome.")
        else:
            for p in encontrados:
                print(f"[{p['data_hora']}] Cliente: {p['nome']} | Itens: {p['pedido']} | Total: R$ {p['preco']:.2f} | Status: {p['status']}")
    else:
        filtro_data = input("Filtrar por data (DD/MM/AAAA) ou deixe vazio para ver todas: ").strip()
        exibidos = 0
        for i, p in enumerate(pedidos, 1):
            if not filtro_data or p['data_hora'].startswith(filtro_data):
                print(f"{i}. [{p['data_hora']}] Cliente: {p['nome']} | Itens: {p['pedido']} | Total: R$ {p['preco']:.2f} | Status: {p['status']}")
                exibidos += 1
        if exibidos == 0:
            print("Nenhuma comanda encontrada para esta data.")
    pausa()

def pagar_pedido():
    limpar_tela()
    print("=== PAGAMENTO DE COMANDA ===\n")
    pedidos = carregar_dados_comandas()
    nome_busca = input("Digite seu nome para localizar a comanda pendente: ").strip().lower()

    pendentes = [p for p in pedidos if nome_busca in p['nome'].lower() and "Pago" not in p['status']]

    if not pendentes:
        print("Nenhuma comanda pendente de pagamento encontrada para este nome.")
        pausa()
        return

    for idx, p in enumerate(pendentes, 1):
        print(f"[{idx}] {p['data_hora']} | {p['nome']} - {p['pedido']} | Valor: R$ {p['preco']:.2f} ({p['status']})")

    try:
        escolha = int(input("\nEscolha o número da comanda para pagar (0 para cancelar): "))
        if escolha == 0:
            return
        if 1 <= escolha <= len(pendentes):
            pedido_alvo = pendentes[escolha - 1]
            print(f"\nTotal a pagar: R$ {pedido_alvo['preco']:.2f}")
            print("Formas de pagamento: 1 - PIX | 2 - Cartão | 3 - Dinheiro")
            forma = input("Escolha a forma de pagamento: ").strip()
            if forma in ["1", "2", "3"]:
                pedido_alvo['status'] = "Pago (Em preparo)"
                salvar_dados_comandas(pedidos)
                print("\nPagamento confirmado! Sua comanda já foi enviada para a cozinha.")
            else:
                print("Forma de pagamento inválida.")
        else:
            print("Opção inválida.")
    except ValueError:
        print("Entrada inválida.")
    pausa()

# ==========================================
# FLUXO PRINCIPAL (LOGIN E OPÇÕES)
# ==========================================

def escolher_perfil():
    while True:
        limpar_tela()
        print("=" * 45)
        print("   BEM-VINDO AO DILETTO SABOR E BOM GOSTO")
        print("=" * 45)
        print("1 - Entrar como Cliente")
        print("2 - Entrar como Administrador")
        print("0 - Sair")
        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            return "cliente"
        elif opcao == "2":
            senha = input("Digite a senha de administrador: ").strip()
            if senha == SENHA_ADMIN:
                print("Acesso autorizado!")
                time.sleep(1)
                return "admin"
            else:
                print("Senha incorreta!")
                time.sleep(1.5)
        elif opcao == "0":
            return None
        else:
            print("Opção inválida.")
            time.sleep(1)

def main():
    carregar_dados()
    perfil = escolher_perfil()

    while perfil is not None:
        menu(perfil)
        opcao = input("Escolha uma opção: ").strip()

        # OPÇÕES DO CLIENTE
        if perfil == "cliente":
            if opcao == "1":
                fazer_pedido()
            elif opcao == "2":
                consultar_pedidos("cliente")
            elif opcao == "3":
                pagar_pedido()
            elif opcao == "4":
                perfil = escolher_perfil()
            elif opcao == "0":
                break
            else:
                print("Opção inválida!")
                time.sleep(1)

        # OPÇÕES DO ADMINISTRADOR
        elif perfil == "admin":
            if opcao == "1":
                configurar_misturas()
            elif opcao == "2":
                adicionar_produto()
            elif opcao == "3":
                gerenciar_produtos()
            elif opcao == "4":
                consultar_pedidos("admin")
            elif opcao == "5":
                alterar_status_pedido()
            elif opcao == "6":
                perfil = escolher_perfil()
            elif opcao == "0":
                break
            else:
                print("Opção inválida!")
                time.sleep(1)

    limpar_tela()
    print("Sistema encerrado. Obrigado pela preferência!")

if __name__ == "__main__":
    main()
