import holoviews as hv
import pandas as pd

# Inicializa a extensão bokeh
hv.extension("bokeh")

# Criando o DataFrame
df = pd.DataFrame({
    "Hours Studied": [1, 2, 3, 4, 5, 6],
    "Score": [45, 50, 60, 70, 78, 88]
})

# Criando o gráfico de dispersão (Scatter)
scatter_plot = hv.Scatter(df, kdims="Hours Studied", vdims="Score").opts(
    size=8,
    color="Score",
    cmap="Viridis",
    title="Study Hours vs Exam Score",
    width=600,  # Definindo largura para melhor visualização no navegador
    height=400
)

# Salvando o gráfico como um arquivo HTML
hv.save(scatter_plot, 'grafico_estudo.html', backend='bokeh')

print("Arquivo 'grafico_estudo.html' gerado com sucesso!")