import sqlite3
from datetime import datetime

# --- Inicializa o banco de dados ---
def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""
    CREATE TABLE IF NOT EXISTS respostas (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        data_envio TEXT,
        p1 TEXT, p2 TEXT, p3 TEXT, p4 TEXT, p5 TEXT, p6 TEXT,
        p7 TEXT, p8 TEXT, p9 TEXT, p10 TEXT, p11 TEXT, p12 TEXT,
        p13 TEXT, p14 TEXT,
        pontuacao_informatica INTEGER,
        pontuacao_web INTEGER,
        pontuacao_manutencao INTEGER,
        pontuacao_dados INTEGER,
        curso_recomendado TEXT
    )
    """)
    conn.commit()
    conn.close()

# --- Sistema de Qualificação ---
def sistema_qualificacao():
    init_db()
    
    print("Bem-vindo(a) ao sistema de orientação para cursos de tecnologia!")
    print("Responda com A, B ou C. Não existem respostas certas ou erradas.\n")
    
    respostas = {}
    perguntas = [
        "1. O que mais te motivou a se inscrever em um curso de tecnologia?\n"
        "A) Curiosidade e vontade de aprender algo novo\n"
        "B) Buscar uma oportunidade de trabalho\n"
        "C) Melhorar no trabalho atual",
        
        "2. Como é seu nível de familiaridade com computador?\n"
        "A) Básico (ligar, usar internet, digitar)\n"
        "B) Intermediário (arquivos, programas, configurações simples)\n"
        "C) Avançado",
        
        "3. Quando você encontra um conteúdo difícil, o que costuma fazer?\n"
        "A) Desisto e tento outra coisa\n"
        "B) Procuro ajuda e continuo\n"
        "C) Tento várias vezes até entender",
        
        "4. Você gosta de resolver problemas ou desafios?\n"
        "A) Não gosto muito\n"
        "B) Depende do problema\n"
        "C) Sim, gosto bastante",
        
        "5. Como você se sente trabalhando com regras, etapas e organização?\n"
        "A) Tenho dificuldade\n"
        "B) Consigo com prática\n"
        "C) Me sinto confortável",
        
        "6. Quanto tempo por semana você consegue dedicar aos estudos?\n"
        "A) Menos de 3 horas\n"
        "B) Entre 3 e 6 horas\n"
        "C) Mais de 6 horas",
        
        "7. Você conseguiria participar de aulas presenciais em um dos turnos (manhã, tarde ou noite), sendo 4h aula de segunda a sexta?\n"
        "A) Sim\nB) Com dificuldade\nC) Não",
        
        "8. O que você espera ao concluir o curso?\n"
        "A) Entender melhor tecnologia\nB) Criar projetos simples\nC) Seguir para estudos mais avançados",
        
        "9. Você costuma estudar sozinho(a) quando necessário?\n"
        "A) Raramente\nB) Às vezes\nC) Frequentemente",
        
        "10. Se algo não funcionar de primeira, como você reage?\n"
        "A) Fico desmotivado(a)\nB) Tento novamente com ajuda\nC) Tento até conseguir",
        
        "11. Você se interessa mais por atividades práticas, como montar, testar ou consertar equipamentos?\n"
        "A) Sim, gosto bastante\nB) Depende da situação\nC) Prefiro atividades mais teóricas",
        
        "12. Você já teve curiosidade em desmontar ou entender como funciona um computador?\n"
        "A) Sim\nB) Um pouco\nC) Nunca tive contato",
        
        "13. Você gosta de trabalhar com informações organizadas, como listas, tabelas ou planilhas?\n"
        "A) Gosto bastante\nB) Mais ou menos\nC) Não gosto muito",
        
        "14. Você se interessa em entender como os dados são armazenados e utilizados nos sistemas?\n"
        "A) Muito\nB) Um pouco\nC) Pouco ou nenhum"
    ]
    
    # --- Recebe respostas ---
    for i, pergunta in enumerate(perguntas, start=1):
        while True:
            resp = input(pergunta + "\nResposta (A/B/C): ").strip().upper()
            if resp in ["A", "B", "C"]:
                respostas[f"p{i}"] = resp
                break
            else:
                print("Resposta inválida! Digite apenas A, B ou C.\n")
    
    # --- Calcula pontuação ---
    pontuacao = {"informatica":0, "web":0, "manutencao":0, "dados":0}

    # Pergunta 1
    pontuacao["web"] += 1

    # Pergunta 2
    p2 = respostas["p2"]
    if p2 == "A":
        pontuacao["informatica"] += 2
    elif p2 == "B":
        pontuacao["web"] += 1
    elif p2 == "C":
        pontuacao["web"] += 2

    # Pergunta 3
    p3 = respostas["p3"]
    if p3 == "B":
        pontuacao["web"] += 1
    elif p3 == "C":
        pontuacao["web"] += 2

    # Pergunta 4
    p4 = respostas["p4"]
    if p4 == "B":
        pontuacao["web"] += 1
    elif p4 == "C":
        pontuacao["web"] += 2

    # Pergunta 5
    p5 = respostas["p5"]
    if p5 == "B":
        pontuacao["web"] += 1
    elif p5 == "C":
        pontuacao["web"] += 2

    # Pergunta 6
    p6 = respostas["p6"]
    if p6 == "B":
        pontuacao["web"] += 1
    elif p6 == "C":
        pontuacao["web"] += 2

    # Pergunta 7
    p7 = respostas["p7"]
    if p7 == "A":
        pontuacao["web"] += 2
    elif p7 == "B":
        pontuacao["web"] += 1

    # Pergunta 8
    p8 = respostas["p8"]
    if p8 == "B":
        pontuacao["web"] += 1
    elif p8 == "C":
        pontuacao["web"] += 2

    # Pergunta 9
    p9 = respostas["p9"]
    if p9 == "B":
        pontuacao["web"] += 1
    elif p9 == "C":
        pontuacao["web"] += 2

    # Pergunta 10
    p10 = respostas["p10"]
    if p10 == "B":
        pontuacao["web"] += 1
    elif p10 == "C":
        pontuacao["web"] += 2

    # Pergunta 11 – Manutenção
    p11 = respostas["p11"]
    if p11 == "A":
        pontuacao["manutencao"] += 2
    elif p11 == "B":
        pontuacao["manutencao"] += 1

    # Pergunta 12 – Manutenção
    p12 = respostas["p12"]
    if p12 == "A":
        pontuacao["manutencao"] += 2
    elif p12 == "B":
        pontuacao["manutencao"] += 1

    # Pergunta 13 – Banco de Dados
    p13 = respostas["p13"]
    if p13 == "A":
        pontuacao["dados"] += 2
    elif p13 == "B":
        pontuacao["dados"] += 1

    # Pergunta 14 – Banco de Dados
    p14 = respostas["p14"]
    if p14 == "A":
        pontuacao["dados"] += 2
    elif p14 == "B":
        pontuacao["dados"] += 1

    nomes = {
        "informatica": "Informática Básica",
        "web": "Programação Web",
        "manutencao": "Manutenção de Micros",
        "dados": "Banco de Dados"
    }

    recomendado = max(pontuacao, key=pontuacao.get)

    # --- Salvar no banco ---
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""
        INSERT INTO respostas (
            data_envio, p1,p2,p3,p4,p5,p6,p7,p8,p9,p10,p11,p12,p13,p14,
            pontuacao_informatica, pontuacao_web, pontuacao_manutencao, pontuacao_dados,
            curso_recomendado
        ) VALUES (?, ?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)
    """, (
        datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        respostas["p1"], respostas["p2"], respostas["p3"], respostas["p4"],
        respostas["p5"], respostas["p6"], respostas["p7"], respostas["p8"],
        respostas["p9"], respostas["p10"], respostas["p11"], respostas["p12"],
        respostas["p13"], respostas["p14"],
        pontuacao["informatica"], pontuacao["web"], pontuacao["manutencao"], pontuacao["dados"],
        nomes[recomendado]
    ))
    conn.commit()
    conn.close()

    # --- Mostrar resultado ---
    print("\n--- Resultado da Avaliação ---")
    print(f"Curso recomendado: {nomes[recomendado]}")
    print("Pontuações:")
    for key, val in pontuacao.items():
        print(f"{nomes[key]}: {val}")

    print("\nObrigado por participar! 🚀")

# --- Execução ---
if __name__ == "__main__":
    sistema_qualificacao()