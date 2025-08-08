# 📉 Calculadora Consignado - Sistema Price

Uma aplicação interativa feita com **Streamlit** para simular empréstimos consignados com parcelas fixas (Sistema Price). Ela permite calcular:

- O valor estimado do empréstimo inicial (valor presente)
- A taxa de juros mensal implícita
- A taxa anual equivalente
- O saldo devedor atual
- O valor para quitação antecipada

## 🔧 Funcionalidades

- Interface amigável com campos para preencher os parâmetros do empréstimo
- Explicações detalhadas sobre os cálculos envolvidos
- Estimativa da taxa de juros utilizando o método de Newton-Raphson
- Layout centralizado com estilo moderno e responsivo

## 📦 Requisitos

- Python 3.7 ou superior
- Streamlit

Instale os requisitos com:

```bash
pip install -r requirements.txt
```

## 🚀 Como rodar

Execute o seguinte comando no terminal:

```bash
streamlit run nome_do_arquivo.py
```

Substitua `nome_do_arquivo.py` pelo nome do seu arquivo Python.

## 🧠 Fórmulas Utilizadas

1. **Valor Presente (Empréstimo)**:
   ```
   VP = Parcela × [1 - (1 + i)^-n] / i
   ```

2. **Taxa de Juros Implícita**:
   - Calculada iterativamente até encontrar a taxa que satisfaz a equação acima.

3. **Saldo Devedor Atual**:
   ```
   Saldo = Parcela × [1 - (1 + i)^-k] / i
   ```

4. **Taxa Anual Equivalente**:
   ```
   Taxa Anual = [(1 + i)^12 - 1] × 100
   ```

## 📌 Observações

- Os valores são estimativas baseadas na média de mercado para consignado (1,5% ao mês).
- O prazo restante não pode ser maior que o prazo total.
- Esta ferramenta é apenas informativa e não substitui a simulação oficial do banco ou instituição financeira.

---

Desenvolvido com ❤️ usando [Streamlit](https://streamlit.io)
