import time

print("🏋️   GymTrack — Validador de Treino")
print("=" * 40)

# --- DADOS DO TREINO ---
exercicio = "agachamento"
peso_kg   = 97
repeticoes = 50

# -------------------------------------------------------
# RF1 — Validar o nome do exercício
# -------------------------------------------------------

if exercicio != "":
    print(f"✅ [RF1] Exercício válido: '{exercicio}'")
else:
    print("❌ [RF1] Exercício inválido: nome não pode ser vazio!")

# -------------------------------------------------------
# RF2 — Peso entre 1 e 300 kg
# -------------------------------------------------------

if 1 <= peso_kg <= 300:
    print(f"✅ [RF2] Peso válido: {peso_kg}kg")
else:
    print("❌ [RF2] Peso inválido: deve estar entre 1 e 300kg")
    
# -------------------------------------------------------
# RF3 — Repetições entre 1 e 50
# -------------------------------------------------------

if 1 <= repeticoes <= 50:
    print(f"✅ [RF3] Repetições válidas: {repeticoes} reps")
else:
    print("❌ [RF3] Repetições inválidas: deve estar entre 1 e 50 reps")

# -------------------------------------------------------
# RNF1 — O registro deve ocorrer em menos de 200ms
# -------------------------------------------------------

inicio = time.time()
# (simulação de processamento)
time.sleep(0.05)
fim = time.time()
tempo_ms = (fim - inicio) * 1000
if tempo_ms < 200:
    print(f"✅ [RNF1] Tempo de registro: {tempo_ms:.2f}ms ← dentro do limite!")
else:
    print(f"❌ [RNF1] Tempo de registro: {tempo_ms:.2f}ms")

# -------------------------------------------------------
# RNF2 — O sistema deve armazenar o peso como float (Confiabilidade)
# -------------------------------------------------------

peso_final = float(peso_kg)
if isinstance(peso_final, float):
    print(f"✅ [RNF2] Tipo de dado garantido: {type(peso_final).__name__} ({peso_final})")
else:
    print("❌ [RNF2] Tipo de dado incorreto: peso deve ser armazenado como float!")

# -------------------------------------------------------
# RNF3 — O sistema deve exibir as unidades de medida (Usabilidade)
# -------------------------------------------------------
if isinstance(peso_kg, (int, float)) and isinstance(repeticoes, int):
    print(f"✅ [RNF3] Saída formatada: {peso_kg}kg e {repeticoes}reps")
else:
    print("❌ [RNF3] Saída mal formatada: unidades de medida ausentes ou incorretas!")