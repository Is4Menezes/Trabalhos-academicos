import tkinter as tk
import random

# Variáveis globais para placar
acertos = 0
erros = 0
indice_diferente = 0
botoes = []

def gerar_cor_rgb():
    return (
        random.randint(50, 205),  # evitar extremos
        random.randint(50, 205),
        random.randint(50, 205)
    )

def rgb_para_hex(rgb):
    return '#%02x%02x%02x' % rgb

def cor_parecida(rgb, desvio=20):
    r, g, b = rgb
    r = min(255, max(0, r + random.choice([-1, 1]) * random.randint(10, desvio)))
    g = min(255, max(0, g + random.choice([-1, 1]) * random.randint(10, desvio)))
    b = min(255, max(0, b + random.choice([-1, 1]) * random.randint(10, desvio)))
    return (r, g, b)

def atualizar_placar():
    label_placar.config(text=f"Acertos: {acertos} | Erros: {erros}")

def verificar_resposta(idx):
    global acertos, erros
    if idx == indice_diferente:
        acertos += 1
    else:
        erros += 1
    atualizar_placar()
    nova_rodada()

def nova_rodada():
    global indice_diferente
    cor_base = gerar_cor_rgb()
    cor_alt = cor_parecida(cor_base)

    hex_base = rgb_para_hex(cor_base)
    hex_alt = rgb_para_hex(cor_alt)

    indice_diferente = random.randint(0, 3)

    for i in range(4):
        cor = hex_alt if i == indice_diferente else hex_base
        botoes[i].config(bg=cor, activebackground=cor)

# Criar janela
root = tk.Tk()
root.title("Jogo das Cores")
root.geometry("300x300")

label_placar = tk.Label(root, text="Acertos: 0 | Erros: 0", font=("Arial", 14))
label_placar.pack(pady=10)

frame_botoes = tk.Frame(root)
frame_botoes.pack()

# Criar os 4 botões
for i in range(2):
    for j in range(2):
        idx = len(botoes)
        btn = tk.Button(frame_botoes, width=20, height=6, command=lambda i=idx: verificar_resposta(i))
        btn.grid(row=i, column=j, padx=5, pady=5)
        botoes.append(btn)

nova_rodada()
root.mainloop()
