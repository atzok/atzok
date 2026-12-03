# Agência de social media: 17 agentes para o Claude Code

Arquivos de exemplo do perfil independente @ia.alemdobasico (IA além do básico). Sem vínculo com a Anthropic.

## O que tem aqui
- `.claude/agents/`: os 17 agentes, um arquivo por cargo.
- `.claude/skills/estudio-social/SKILL.md`: o manual da esteira (etapas, portões, regras).
- `docs/estudio-social.md`: organograma e tabela da cadeia.
- `.gitignore`: deixa a pasta `trabalhos/` (material de cliente) fora do Git.

## Antes de começar
Você precisa do Claude Code instalado e logado. Ele vem nos planos pagos do Claude (Pro, Max, Ultra, Team e Enterprise) ou funciona com uma conta do Console, com cobrança por uso. Fonte: support.claude.com e code.claude.com/docs, conferido em 03/12/2026. Preços: claude.com/pricing.

## Instalar
1. Descompacte este .zip.
2. Coloque a pasta `.claude/` (e, se quiser, `docs/` e `.gitignore`) na raiz da pasta do seu projeto, por exemplo `minha-agencia/`. Ou use a própria pasta `agencia-17-agentes/` como projeto. A pasta `.claude/` começa com ponto e pode ficar oculta: no Mac, Cmd+Shift+. no Finder; no Windows, Exibir › Itens ocultos.
3. Abra o terminal nessa pasta e rode `claude`.
4. Chame a agência: `/estudio-social Nome do Cliente`. Ou um agente só: digite `@`, escolha o agente na lista e peça. Escrevendo à mão, use `@agent-` + o nome (ex.: `@agent-pesquisador diagnostique o perfil da Clínica Exemplo`).

## Bom saber
- Os agentes vêm afinados para saúde, estética e negócio local. Para outro nicho, edite os arquivos `.md`: é texto comum.
- Algumas skills citadas nos agentes são opcionais. Se não estiverem instaladas, o agente segue sem elas.
- Nenhum agente envia mensagem ao cliente, publica ou agenda de verdade sem você mandar.
- Revise tudo antes de enviar a um cliente. A revisão de compliance aponta riscos, mas não substitui advogado nem conselho profissional. Nenhum resultado é garantido.
