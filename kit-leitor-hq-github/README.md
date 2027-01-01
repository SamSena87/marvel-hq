# Kit Leitor de HQs Próprio (GitHub Pages)

Tenha seu próprio leitor online de **HQs, mangás e webtoons**, 100% gratuito, responsivo (PC e celular) e sem mensalidades. Este kit inclui o leitor web completo, o script de organização automática e a automação via **GitHub Actions** para atualizar seu catálogo sozinho sempre que você subir uma nova edição.

> **Aviso Legal:** Este kit contém apenas o código-fonte, a automação e a documentação. Ele não acompanha arquivos de quadrinhos protegidos por direitos autorais. Utilize o sistema para organizar suas próprias obras, quadrinhos independentes, materiais em domínio público ou arquivos pessoais.

---

## O que vem no kit

* `index.html` — Leitor web em modo escuro com navegação por setas/botões, modo página única, modo leitura contínua e **marcador automático de leitura** (salva a edição e a página em que você parou).
* `gerar_catalogo.py` — Script em Python que varre a pasta `hqs/`, ordena sagas, edições e páginas automaticamente em ordem natural/numérica e gera o `catalogo.json`.
* `.github/workflows/atualizar-catalogo.yml` — Workflow do GitHub Actions que executa o script automaticamente a cada novo envio para a pasta `hqs/`.
* `catalogo.json` — Arquivo inicial de índice do seu acervo.
* `hqs/` — Pasta onde você organiza suas sagas e edições em imagens (`.jpg`, `.jpeg`, `.png` ou `.webp`).

---

## Estrutura de pastas recomendada

```text
meu-acervo-hq/
├── index.html
├── gerar_catalogo.py
├── catalogo.json
├── README.md
├── .github/
│   └── workflows/
│       └── atualizar-catalogo.yml
└── hqs/
    └── nome-da-saga/
        ├── 01-edicao/
        │   ├── 000.jpg
        │   ├── 001.jpg
        │   └── 002.jpg
        └── 02-edicao/
            ├── 000.jpg
            └── 001.jpg
