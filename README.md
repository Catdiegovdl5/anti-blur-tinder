# Analytic Scale: Profile Dashboard Engine

Um ecossistema arquitetônico de alto desempenho focado em renderização analítica, construído sobre princípios rígidos de Engenharia de Software e Segurança de Dados (Server-Side Rendering simulado).

## 🚀 O Diferencial Arquitetural

Diferente de implementações front-end cruas que dependem de manipulação de DOM para "esconder" paywalls (o que permite burlar via *DevTools*), este projeto emprega a lógica de **Segurança na Origem**.

A aplicação foi projetada segregando a camada de dados em *Tiers* diretamente no **FastAPI**, servindo como uma barreira impermeável de *Server-Side Filtering*.

- **Tier Free:** O payload é fisicamente truncado na rede. O frontend não tem como desvendar dados ocultos, reduzindo a superfície de ataque a zero. Imagens recebem placeholders e *bios* são cortadas.
- **Tier Premium:** O payload nativo de alta resolução é transferido para renderização assíncrona.

## ⚡ Performance: DOM Nativo & Lazy Loading

No Frontend, abandonamos o *overhead* de Virtual DOMs (como React) em prol da execução direta em memória via **Vanilla JS**. Isso resulta em latência ultrabaixa para hardwares modestos (como máquinas limitadas a 16GB de RAM atuando como servidores).

Para lidar com alto volume de dados em tela:
*   **Intersection Observer API**: As imagens não saturam a rede no boot. Elas são cacheadas em memória `(new Image())` e injetadas no layout apenas quando entram no viewport, mitigando Memory Leaks e garantindo *60fps* durante o scroll.
*   **Filtros Cross-Tag (Client-Side)**: Uma base de pesquisa analítica que varre *JSON arrays* de descritores no lado do cliente instantaneamente, permitindo o agrupamento (Tag Cloud) em tempo de execução sem requisições adicionais ao servidor.

## 🛠 Stack Tecnológica

- **Backend:** Python (FastAPI, Uvicorn) - Arquitetura SSR / Data Parser.
- **Frontend:** HTML5, CSS3 Custom Properties, Vanilla JavaScript (ES6+).
- **Dados:** JSON (Indexado em memória simulando um Data Lake).

## ⚙️ Inicialização Rápida (Deploy Local)

**1. Dependências:**
Certifique-se de possuir o Python instalado no ambiente.
```bash
pip install fastapi uvicorn
```

**2. Iniciando a Barreira de Segurança (Backend):**
```bash
uvicorn main:app --reload
```
A API inicializará o serviço na porta TCP `8000` (http://127.0.0.1:8000/api/profiles).

**3. Injetando a View:**
Basta abrir o arquivo `frontend/index.html` em qualquer navegador atual.

---

> _"A verdadeira inteligência não está em contornar o bloqueio visual do cliente, mas em orquestrar o cofre no servidor."_
