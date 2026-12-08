import json
import time
from pathlib import Path

from responder import responder

PASTA = Path("avaliacao")

casos = json.loads((PASTA / "casos.json").read_text(encoding="utf-8"))

resultados = []
for caso in casos:
    inicio = time.time()
    texto, trechos = responder(caso["pergunta"])
    segundos = round(time.time() - inicio, 2)

    resultados.append({
        **caso,
        "resposta": texto,
        "trechos": trechos,
        "segundos": segundos,
    })
    print(f"{caso['id']:>2} [{caso['categoria']}] ok ({segundos}s)")

(PASTA / "respostas.json").write_text(
    json.dumps(resultados, ensure_ascii=False, indent=2, default=str),
    encoding="utf-8",
)
print(f"\n{len(resultados)} respostas salvas em avaliacao/respostas.json")