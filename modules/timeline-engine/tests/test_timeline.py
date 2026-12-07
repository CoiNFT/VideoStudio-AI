import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from timeline_mapper import construir_ranges, mapear_evento

FPS = 30
TOTAL = 120

cortes = [
    {"startSeconds": 1.0, "endSeconds": 2.0}
]

_, ranges, duracao = construir_ranges(cortes, FPS, TOTAL)

assert duracao == 90

def evento(nome, inicio, fim):
    return mapear_evento(
        {"id": nome, "startMs": inicio, "endMs": fim},
        ranges,
        FPS,
        TOTAL
    )["mapping"]

# 1. Evento completamente preservado.
r = evento("preservado", 500, 800)
assert r["status"] == "mapped"
assert r["fragmentCount"] == 1
assert r["fragments"][0]["timelineStartFrame"] == 15

# 2. Evento completamente dentro do corte.
r = evento("removido", 1100, 1500)
assert r["status"] == "removed_by_cuts"
assert r["fragmentCount"] == 0

# 3. Evento atravessa o corte e precisa ser dividido.
r = evento("dividido", 800, 2200)
assert r["status"] == "partially_removed_by_cuts"
assert r["fragmentCount"] == 2
assert r["preservedFrames"] == 12

# 4. Evento termina exatamente no início do corte.
r = evento("limite_antes", 800, 1000)
assert r["status"] == "mapped"
assert r["fragmentCount"] == 1
assert r["fragments"][0]["timelineEndFrameExclusive"] == 30

# 5. Evento começa exatamente no fim do corte.
r = evento("limite_depois", 2000, 2200)
assert r["status"] == "mapped"
assert r["fragmentCount"] == 1
assert r["fragments"][0]["timelineStartFrame"] == 30

# 6. Cortes sobrepostos precisam ser rejeitados.
try:
    construir_ranges([
        {"startSeconds": 1.0, "endSeconds": 2.0},
        {"startSeconds": 1.5, "endSeconds": 2.5}
    ], FPS, TOTAL)
except ValueError:
    pass
else:
    raise AssertionError("Cortes sobrepostos foram aceitos.")

# 7. Evento com duração inválida precisa ser rejeitado.
try:
    evento("invalido", 1500, 1500)
except ValueError:
    pass
else:
    raise AssertionError("Evento sem duracao foi aceito.")

print("===== TESTES DO VISUAL PLANNER =====")
print("PASSOU: evento preservado")
print("PASSOU: evento totalmente removido")
print("PASSOU: evento dividido em dois fragmentos")
print("PASSOU: limite antes do corte")
print("PASSOU: limite depois do corte")
print("PASSOU: rejeicao de cortes sobrepostos")
print("PASSOU: rejeicao de evento com duracao zero")
print("")
print("TODOS OS 7 TESTES PASSARAM.")
