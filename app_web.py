import streamlit as st

# Configuração da página da web
st.set_page_config(page_title="Listcompras", page_icon="🛒", layout="centered")

# Título do aplicativo na tela
st.title("🛒 Listcompras")
st.caption("Crie sua lista de compras organizada de A a Z com soma de valores em tempo real!")

# Criamos uma "sessão" para guardar os itens na memória da página web
if "lista_produtos" not in st.session_state:
    st.session_state.lista_produtos = []

# --- FORMULÁRIO DE ENTRADA ---
# Usamos um formulário para que a página não recarregue toda vez que a pessoa digitar uma letra
with st.form(key="formulario_item", clear_on_submit=True):
    col1, col2 = st.columns([2, 1]) # Divide a tela em duas colunas (Produto maior, Preço menor)
    
    with col1:
        nome_produto = st.text_input("Produto:", placeholder="Ex: Arroz")
    with col2:
        preco_produto = st.text_input("Preço R$:", placeholder="Ex: 10.50")
        
    botao_adicionar = st.form_submit_button(label="Adicionar Item")

# --- LÓGICA DE ADICIONAR ---
if botao_adicionar and nome_produto.strip():
    # Valida o preço digitado (aceita ponto ou vírgula)
    try:
        texto_limpo = preco_produto.strip().replace(",", ".")
        valor_final = float(texto_limpo) if texto_limpo else 0.0
    except ValueError:
        valor_final = 0.0

    # Adiciona o novo produto na nossa lista guardada na sessão
    st.session_state.lista_produtos.append({
        "nome": nome_produto.strip(),
        "preco": valor_final
    })

# --- LÓGICA DE REMOVER ---
# Se o usuário clicar no botão de apagar de algum item
if "remover_index" in st.session_state:
    idx_para_remover = st.session_state.remover_index
    st.session_state.lista_produtos.pop(idx_para_remover)
    del st.session_state.remover_index # Limpa a ação para não repetir

# --- EXIBIÇÃO DA LISTA ---
st.subheader("Sua Lista de Compras:")

# 1. Ordena a lista em ordem alfabética pelo nome do produto antes de mostrar na tela
itens_ordenados = sorted(
    enumerate(st.session_state.lista_produtos), 
    key=lambda x: x[1]["nome"].lower()
)

total_acumulado = 0.0

# Se a lista estiver vazia, avisa o usuário
if not itens_ordenados:
    st.info("Sua lista está vazia. Adicione produtos acima!")
else:
    # Mostra cada item ordenado com um botão de excluir ao lado
    for original_idx, item in itens_ordenados:
        total_acumulado += item["preco"]
        
        # Cria uma linha com o texto do item e o botão de remover
        col_texto, col_btn = st.columns([5, 1])
        
        with col_texto:
            st.markdown(f"**• {item['nome']}** — R$ {item['preco']:.2f}")
        with col_btn:
            # Botão em formato de X para remover o item específico
            if st.button("❌", key=f"btn_{original_idx}"):
                st.session_state.remover_index = original_idx
                st.rerun() # Recarrega a página para atualizar a lista

# --- PAINEL DO VALOR TOTAL ---
st.divider()
st.metric(label="Total Estimado", value=f"R$ {total_acumulado:.2f}")
