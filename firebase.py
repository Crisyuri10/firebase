# import requests
# import json



# link = "https://meuprojetocris-default-rtdb.firebaseio.com/"


# # Criar uma venda (POST)
# dados = {'cliente':'afonso', 'preco': 150, 'produto': 'xbox' }
# requisicao = requests.post(f'{link}/Vendas/.json', data=json.dumps(dados))
# print(requisicao)
# print(requisicao.text)


# import requests
# import json
# import urllib3

# # Desativa avisos de SSL
# urllib3.disable_warnings()

# link = "https://meuprojetocris-default-rtdb.firebaseio.com"

# # Criar uma venda (POST)
# dados = {
#     'cliente': 'jogador',
#     'preco': 150,
#     'produto': 'xbox'
# }

# requisicao = requests.post(
#     f'{link}/Vendas.json',
#     data=json.dumps(dados),
#     verify=False,   # <<< ESSENCIAL para sua rede
#     timeout=10
# )

# print(requisicao.status_code)
# print(requisicao.text)






# # Criar um novo produto (POST)
# dados = {
#     'nome': 'computador',
#     'preco': 150,
#     'quantidade': 80
# }

# requisicao = requests.post(
#     f'{link}/Produtos.json',
#     data=json.dumps(dados),
#     verify=False,   # <<< ESSENCIAL para sua rede
#     timeout=10
# )

# print(requisicao.status_code)
# print(requisicao.text)





import streamlit as st
import requests
import json
import urllib3

# Desativa avisos SSL
urllib3.disable_warnings()

link = "https://meuprojetocris-default-rtdb.firebaseio.com"


# ======================
# FORMULÁRIO DE VENDAS
# ======================
st.subheader("🛒 Nova Venda")

with st.form("form_venda"):
    cliente = st.text_input("Cliente")
    produto = st.text_input("Produto")
    preco = st.number_input("Preço", min_value=0.0, step=1.0)

    enviar_venda = st.form_submit_button("Cadastrar Venda")

    if enviar_venda:
        dados_venda = {
            "cliente": cliente,
            "produto": produto,
            "preco": preco
        }

        requisicao = requests.post(
            f"{link}/Vendas.json",
            data=json.dumps(dados_venda),
            verify=False,
            timeout=10
        )

        if requisicao.status_code == 200:
            st.success("✅ Venda cadastrada com sucesso!")
        else:
            st.error("❌ Erro ao cadastrar venda")


# ======================
# FORMULÁRIO DE PRODUTOS
# ======================
st.subheader("📦 Novo Produto")

with st.form("form_produto"):
    nome = st.text_input("Nome do Produto")
    preco_produto = st.number_input("Preço do Produto", min_value=0.0, step=1.0)
    quantidade = st.number_input("Quantidade", min_value=0, step=1)

    enviar_produto = st.form_submit_button("Cadastrar Produto")

    if enviar_produto:
        dados_produto = {
            "nome": nome,
            "preco": preco_produto,
            "quantidade": quantidade
        }

        requisicao = requests.post(
            f"{link}/Produtos.json",
            data=json.dumps(dados_produto),
            verify=False,
            timeout=10
        )

        if requisicao.status_code == 200:
            st.success("✅ Produto cadastrado com sucesso!")
        else:
            st.error("❌ Erro ao cadastrar produto")
