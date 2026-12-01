import streamlit as st

# LISTA DE DICIONÁRIOS COM PERSISTÊNCIA DA SESSÃO
if "pessoas" not in st.session_state:
    st.session_state.pessoas = []

st.title("Sistema de Cadastro de Clientes")

opcao = st.sidebar.selectbox(
    "Escolha uma opção:",
    ["Cadastrar", "Consultar", "Excluir", "Dashboard"]
)

# CADASTRAR
if opcao == "Cadastrar":

    st.subheader("Cadastro de pessoas")
    id = st.number_input("ID:", min_value=1, step=1)
    nome = st.text_input("Nome:")
    peso = st.number_input("Peso:")
    altura = st.number_input("Altura:")

    if st.button("Cadastrar"):

        pessoa = {
            "id": id,
            "nome": nome,
            "peso": peso,
            "altura": altura
        }

        st.session_state.pessoas.append(pessoa)

        st.success("Cadastro realizado!")

# CONSULTAR
elif opcao == "Consultar":

    st.subheader("Pessoas cadastradas")

    st.dataframe(st.session_state.pessoas)

# EXCLUIR
elif opcao == "Excluir":

    st.subheader("Excluir pessoa")

    id = st.number_input("Digite o ID:", min_value=1, step=1)

    if st.button("Excluir"):

        for pessoa in st.session_state.pessoas:
            if pessoa["id"] == id:
                st.session_state.pessoas.remove(pessoa)
                st.success("Pessoa excluída!")
                break
        else:
            st.error("ID não encontrado!")

#GRÁFICO
elif opcao == "Dashboard":
    dados = st.session_state.pessoas

    if dados:
        st.subheader("Gráfico de pesos")
        st.bar_chart(
            dados,
            x="nome",
            y="peso"
        )
    else:
        st.info("Nenhuma pessoa cadastrada!")
