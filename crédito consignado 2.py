import streamlit as st
import math

# Configuração da página
st.set_page_config(
    page_title="Calculadora de Saldo Devedor - Price",
    page_icon="💰",
    layout="centered"
)

# Estilo CSS
st.markdown("""
    <style>
    .main { max-width: 650px; padding: 1.5rem; font-family: Arial, sans-serif; }
    .header { background-color: #003366; color: white; padding: 15px; border-radius: 5px; margin-bottom: 20px; }
    .form-container { background-color: #f8f8f8; padding: 20px; border-radius: 5px; border: 1px solid #ddd; }
    .result-container { background-color: #e6f2ff; padding: 15px; border-radius: 5px; border-left: 4px solid #0066cc; margin-top: 20px; }
    .stButton>button { background-color: #0066cc; color: white; font-weight: bold; width: 100%; padding: 10px; border-radius: 5px; }
    .error-box { background-color: #ffeeee; padding: 15px; border-radius: 5px; border-left: 4px solid #cc0000; margin: 20px 0; }
    </style>
""", unsafe_allow_html=True)

# Cabeçalho
st.markdown("""
    <div class="header">
        <h1 style="margin: 0; text-align: center;">Calculadora de Saldo Devedor</h1>
        <p style="margin: 5px 0 0 0; text-align: center;">Sistema Price - Parcelas Fixas</p>
    </div>
""", unsafe_allow_html=True)

# Função para encontrar taxa a partir de parcela e prazo
def calcular_taxa(P, n, VP_estimado):
    """Calcula taxa via bisseção"""
    def f(i):
        if i == 0:
            return P * n - VP_estimado
        return P * (1 - (1 + i) ** -n) / i - VP_estimado

    a, b = 0.000001, 1  # intervalo de 0.0001% a 100% a.m.
    for _ in range(100):
        mid = (a + b) / 2
        if abs(f(mid)) < 1e-8:
            return mid
        if f(a) * f(mid) < 0:
            b = mid
        else:
            a = mid
    return (a + b) / 2

# Função para saldo devedor
def saldo_devedor(P, i, k):
    if i == 0:
        return P * k
    return P * (1 - (1 + i) ** -k) / i

# Formulário
with st.container():
    st.markdown('<div class="form-container">', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        valor_parcela = st.number_input(
            "Valor da Parcela (R$)", min_value=0.01, value=500.00, step=10.0, format="%.2f"
        )
    with col2:
        prazo_total = st.number_input(
            "Prazo Total (meses)", min_value=1, value=24, step=1, max_value=360
        )

    parcelas_pagas = st.number_input(
        "Parcelas já Pagas", min_value=0, max_value=prazo_total - 1, value=12, step=1
    )

    calcular = st.button("Calcular Saldo Devedor")
    st.markdown('</div>', unsafe_allow_html=True)

# Processamento
if calcular:
    try:
        prazo_restante = prazo_total - parcelas_pagas

        # Estimativa inicial do VP só para achar taxa
        VP_estimado = valor_parcela * prazo_total * 0.8
        taxa_mensal = calcular_taxa(valor_parcela, prazo_total, VP_estimado)

        # Cálculo real do valor financiado
        valor_financiado = saldo_devedor(valor_parcela, taxa_mensal, prazo_total)

        # Saldo devedor atual
        saldo_atual = saldo_devedor(valor_parcela, taxa_mensal, prazo_restante)

        taxa_anual = ((1 + taxa_mensal) ** 12 - 1) * 100

        st.markdown('<div class="result-container">', unsafe_allow_html=True)
        st.markdown("### 📊 Resultados")
        col1, col2 = st.columns(2)
        with col1:
            st.markdown(f"**Valor Financiado:** R$ {valor_financiado:,.2f}")
            st.markdown(f"**Taxa Mensal:** {taxa_mensal*100:.4f}%")
        with col2:
            st.markdown(f"**Taxa Anual:** {taxa_anual:.2f}%")
            st.markdown(f"**Saldo Devedor:** R$ {saldo_atual:,.2f}")
        st.markdown(f"**Parcelas Pagas/Restantes:** {parcelas_pagas}/{prazo_restante}")
        st.markdown('</div>', unsafe_allow_html=True)

    except Exception as e:
        st.markdown('<div class="error-box">', unsafe_allow_html=True)
        st.error(f"⚠️ Erro no cálculo: {str(e)}")
        st.markdown('</div>', unsafe_allow_html=True)
