import json
import os
import re

ROOT_DIR = "hqs"
EXTS = (".jpg", ".jpeg", ".png", ".webp")


def natural_key(text):
  return [int(c) if c.isdigit() else c.lower() for c in re.split(r"(\d+)", text)]


def format_title(slug):
  return slug.replace("-", " ").replace("_", " ").title()


catalogo = {"acervo": "Marvel Comics - Cronologia", "sagas": []}

if os.path.isdir(ROOT_DIR):
  sagas = sorted(
      [
          d
          for d in os.listdir(ROOT_DIR)
          if os.path.isdir(os.path.join(ROOT_DIR, d))
      ],
      key=natural_key,
  )
  for saga_slug in sagas:
    saga_path = os.path.join(ROOT_DIR, saga_slug)
    edicoes = []
    ed_dirs = sorted(
        [
            d
            for d in os.listdir(saga_path)
            if os.path.isdir(os.path.join(saga_path, d))
        ],
        key=natural_key,
    )
    for idx, ed_slug in enumerate(ed_dirs, start=1):
      ed_path = os.path.join(saga_path, ed_slug)
      paginas = sorted(
          [
              f
              for f in os.listdir(ed_path)
              if f.lower().endswith(EXTS)
              and os.path.isfile(os.path.join(ed_path, f))
          ],
          key=natural_key,
      )
      if not paginas:
        continue
      edicoes.append({
          "id": ed_slug,
          "ordem": idx,
          "titulo": format_title(ed_slug),
          "autores": "",
          "pasta": f"{ROOT_DIR}/{saga_slug}/{ed_slug}",
          "paginas": paginas,
      })
    if edicoes:
      catalogo["sagas"].append({
          "id": saga_slug,
          "titulo": format_title(saga_slug),
          "edicoes": edicoes,
      })

with open("catalogo.json", "w", encoding="utf-8") as f:
  json.dump(catalogo, f, ensure_ascii=False, indent=2)

print("catalogo.json atualizado com sucesso!")
