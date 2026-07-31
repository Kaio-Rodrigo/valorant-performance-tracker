import requests
import pandas as pd
from tabulate import tabulate
import matplotlib.pyplot as plt
import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("VALORANT_API_KEY")

match_numbers = 10 #Max 10, Min 2

name = "SEU_NOME"
tag = "SUA_TAG"

header_api = {"Authorization": api_key}

url = f"https://api.henrikdev.xyz/valorant/v3/matches/br/{name}/{tag}?mode=competitive&size={match_numbers}"

response= requests.get(url, headers=header_api)

data = response.json()

all_matchs = data["data"]
my_history = []

controle = 0

# Percorre todas as partidas retornadas pela API
for match in all_matchs:

    # Percorre a lista de jogadores da partida
    for player in match["players"]["all_players"]:
        # Interrompe o loop ao localizar o jogador alvo
        if player["name"] == name:
            my_data = player
            break

    # Incrementa o controle e calcula as métricas de K/D, K/D/A e taxa de Headshot
    controle = controle + 1
    deaths = my_data["stats"]["deaths"]
    if deaths == 0:
        deaths = 1
    total_shots = (my_data["stats"]["headshots"] + my_data["stats"]["bodyshots"] + my_data["stats"]["legshots"])
    kd = (my_data["stats"]["kills"]) / deaths
    kda = (my_data["stats"]["kills"] + my_data["stats"]["assists"]) / deaths
    if total_shots == 0:
        hs_ratio = 0
    else:
        hs_ratio = my_data["stats"]["headshots"] / total_shots

    # Organiza as métricas relevantes da partida em um dicionário estruturado
    summary = {
        "Partida": controle,
        "Agente": my_data["character"],
        "Kills": my_data["stats"]["kills"],
        "Mortes": my_data["stats"]["deaths"],
        "Assistências": my_data["stats"]["assists"],
        "Usos do C": my_data["ability_casts"]["c_cast"],
        "Usos do Q": my_data["ability_casts"]["q_cast"],
        "Usos do E": my_data["ability_casts"]["e_cast"],
        "Usos da ULT": my_data["ability_casts"]["x_cast"],
        "KD": round(kd, 2),
        "KDA": round(kda, 2),
        "Porcentual de HS": round(hs_ratio * 100, 2)
    }

    # Armazena o resumo da partida no histórico geral
    my_history.append(summary)

df = pd.DataFrame(my_history)

# Formata a tabela
formatted_df = tabulate(
    df,
    headers='keys',
    tablefmt='fancy_grid',
    stralign='center',
    numalign='center',
    showindex=False
)

# Obtém o comprimento do título
title = "Ultimas 10 Partidas"
title_size = len(title)

# Centraliza o título com base na largura da tabela formatada
center_align_calc = len(formatted_df.split('\n')[0]) + int(round(title_size / 2)) 

print(title.center(center_align_calc))
print(formatted_df)

plt.figure(figsize=(12, 7))

plt.plot(df["Partida"], df["KD"], color='blue', linewidth=2)

plt.title(f"KD das últimas 10 partidas")
plt.xlabel("Partida (1 = Mais Recente)")
plt.ylabel("KD")

plt.axhline(y=1, color='red', linestyle='--')

max_kd = df["KD"].max()
min_kd = df["KD"].min()

plt.xlim(0.5, match_numbers + 0.5)
plt.xticks(df["Partida"])
plt.ylim(min_kd - 0.2, max_kd + 0.2)

kds = df["KD"].tolist()
matchs = df["Partida"].tolist()

# Adiciona rótulos de desempenho para cada partida no gráfico
for i in range(len(kds)):
    x = matchs[i]
    y = kds[i]

    # Define o deslocamento em caso de alta
    displacement_y = 10
    align_v = 'bottom'

    # Verifica se o índice corresponde ao índice da primeira partida
    if i > 0:

        # Verifica se houve queda no K/D em relação à partida anterior
        if y < kds[i-1]:
            displacement_y = -10
            align_v = 'top'
    else:

        # Avalia a inclinação inicial com base na próxima partida
        if y < kds[1]:
            displacement_y = -10
            align_v = 'top'
    
    plt.annotate(
        f"KD: {y: .2f}", # Define o texto da etiqueta
        (x, y), # Posiciona a etiqueta nas coordenadas exatas do ponto
        textcoords="offset points",
        xytext=(0, displacement_y), # Define o deslocamento vertical (em pixels)
        ha='center', # Centraliza o alinhamento horizontal
        va=align_v, # Define o alinhamento vertical
        fontsize=9,
        fontweight='bold'
    )

plt.grid(True)
plt.show()