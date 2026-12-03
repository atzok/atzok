## graphify

This project has a knowledge graph at graphify-out/ with god nodes, community structure, and cross-file relationships.

Rules:
- When graphify-out/graph.json exists, run `graphify query "<question>"` before your first grep, search or source-file read for a codebase question, and put this rule in every subagent prompt that explores code. Read raw files only for lines the graph or an earlier read already located. Use `graphify path "<A>" "<B>"` for relationships and `graphify explain "<concept>"` for focused concepts. When the answer is under a Markdown heading, `graphify section "<heading>"` prints that section's text, so the .md need not be opened. These return a scoped subgraph, usually much smaller than GRAPH_REPORT.md or raw grep output.
- If graphify-out/wiki/index.md exists, use it for broad navigation instead of raw source browsing.
- Read graphify-out/GRAPH_REPORT.md only for broad architecture review or when query/path/explain do not surface enough context.
- After modifying code, run `graphify update .` to keep the graph current (AST-only, no API cost).
- A committed graphify-out/graph.json is rewritten whole on every build, so a large diff to it in a pull request is expected. Do not flag it as churn or suggest skipping the graph rebuild or its hooks.

## Figma designs

Before turning a Figma design into code, read `docs/figma-design-system-rules.md` (brand tokens, scene format, safe areas, assets).

## Caderno do Ätzøk

`docs/ATZOK.md` is the central notebook for everything about Ätzøk (artist, releases, shows, agenda, brand, decisions). Read it at the start of any Ätzøk conversation, and whenever something new about Ätzøk comes up, update the relevant section and add a dated entry to its "Diário".

## Agência de social media

Este repositório tem uma agência de social media com 17 agentes em `.claude/agents/`, conduzida pela skill `agencia-social` (`.claude/skills/agencia-social/SKILL.md`). Organograma e cadeia: `docs/agencia-social.md`. Jobs ficam em `trabalhos/<cliente>/`, fora do Git, com uma exceção: `trabalhos/atzok/` é versionada, porque o Ätzøk é o dono do repositório. Cliente atual: **Ätzøk** (o próprio Caio). Todo agente que trabalhar para o Ätzøk lê antes `docs/ATZOK.md` e `trabalhos/atzok/`. Nenhum agente envia mensagem, publica ou agenda de verdade sem ordem do usuário.
