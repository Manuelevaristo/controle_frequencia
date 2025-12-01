import streamlit as st
from datetime import datetime, timedelta

st.title("Calculadora de Horário de Saída (6h de Trabalho)")

st.write("Selecione os horários e veja automaticamente a hora de saída.")

# Função auxiliar para criar selectBox de horário

def select_time(label):
    col1, col2 = st.columns(2)
    with col1:
        hour = st.selectbox(f"Hora - {label}", list(range(0, 24)), key=f"h_{label}")
    with col2:
        minute = st.selectbox(f"Minutos - {label}", list(range(0, 60, 5)), key=f"m_{label}")
    return hour, minute

# Coleta dos horários
h_in, m_in = select_time("Entrada")
h_out_l, m_out_l = select_time("Saída para Almoço")
h_in_l, m_in_l = select_time("Retorno do Almoço")

# Meta de horas de trabalho
horas_trabalho = st.slider("Horas totais de trabalho", 4, 12, 6)

# Calcular
if st.button("Calcular Horário de Saída"):
    formato = "%H:%M"

    entrada = datetime.strptime(f"{h_in:02d}:{m_in:02d}", formato)
    saida_almoco = datetime.strptime(f"{h_out_l:02d}:{m_out_l:02d}", formato)
    retorno_almoco = datetime.strptime(f"{h_in_l:02d}:{m_in_l:02d}", formato)

    antes_almoco = saida_almoco - entrada
    horas_necessarias = timedelta(hours=horas_trabalho) - antes_almoco
    saida_final = retorno_almoco + horas_necessarias

    st.success(f"Horário estimado de saída: **{saida_final.strftime('%H:%M')}**")