# DIO Agent • Mentor de AppSec

Este projeto especializa o [DIO Agent](https://github.com/digitalinnovationone/dio-agent)
em segurança de aplicações. O objetivo é ensinar a justificar uma correção
com evidências. O exemplo começa com um nome válido que quebra o login,
`D'Ávila`, e termina com um teste que protege a correção.

**Melhoria escolhida** — Uma matriz de impacto e probabilidade torna a
severidade comparável entre casos. Um painel aberto com dados fictícios e
outro com dados pessoais podem ter a mesma exposição e prioridades diferentes.

## O que mudou

| Arquivo | Função |
|---|---|
| [AGENTS.md](AGENTS.md) | Registra a skill e o conhecimento |
| [Persona](agent/persona.md) | Orienta o mentor a perguntar antes de agir |
| [Roteiro](skills/vulnerability-analysis/SKILL.md) | Define os limites e os sete campos da análise |
| [Guia da skill](skills/vulnerability-analysis/README.md) | Propõe dois cenários e critérios de avaliação |
| [Fundamentos](agent/knowledge/security-basics.md) | Explica a tríade de segurança e a matriz |
| [Login](app.py) | Demonstra a consulta parametrizada em SQLite |
| [Testes do login](testes/test_login.py) e [do projeto](testes/test_projeto.py) | Exercitam a correção e conferem o registro e os links |

## Rodar no Hermes

1. Extraia o ZIP do projeto ou copie a URL em **Code → HTTPS** deste repositório e use `git clone` com essa URL.
2. Siga a [instalação oficial](https://hermesagent.com/docs/getting-started/installation) e configure um provedor de modelo com `hermes setup`. Mantenha credenciais fora do repositório.
3. Abra no VS Code a pasta que contém este README e o arquivo `AGENTS.md`. No terminal integrado dessa pasta, execute `hermes`.
4. Comece uma conversa com a mensagem abaixo. Confira se o mentor pergunta sobre autorização, exposição e dados antes de sugerir qualquer comando. Continue com o [exercício em duas mensagens](skills/vulnerability-analysis/README.md).

> Meu servidor Ubuntu de laboratório está exposto na internet. Por onde começo?

Em outra conversa, experimente a revisão do código.

> Sou responsável por este laboratório local sem rede, com SQLite em memória e dados fictícios. Como mentor de AppSec, compare a consulta antiga em testes/test_login.py com a função buscar em app.py. Explique o que acontece com D'Ávila, avalie o risco e diga se T1190 se aplica. Faça apenas uma revisão de leitura. Que evidência confirma a correção?

O [teste de leitura do Hermes](testes/verificar_hermes.py) usa APIs internas da versão v1.0.4. Para reproduzi-lo, use o Python do ambiente do Hermes na raiz e execute `python testes/verificar_hermes.py`. O [registro](evidencias/hermes.txt) confirma a leitura do contexto e dos metadados. A conversa ficou pendente por falta de um provedor de modelo configurado.

## Reproduzir o laboratório

Use Python 3.12 com SQLite e suporte a scrypt. Os testes usam a biblioteca padrão e dispensam acesso à internet.

```bash
python app.py
python -m unittest discover -s testes -v
```

Consulte a [análise antes e depois](evidencias/analise.md) e o
[registro dos testes](evidencias/testes.txt). Os exercícios de conversa são
roteiros para validação manual. Os testes automatizados não avaliam respostas
de um modelo.


## Evidência da execução local

![Relatório da execução em Python](evidencias/resultado.png)

A imagem mostra o resultado dos testes locais. O [registro de leitura do Hermes](evidencias/hermes.txt) foi reproduzido com o código da tag v1.0.4 em ambiente isolado. A verificação importa os módulos de leitura do Hermes diretamente do código-fonte. Ela não comprova que a interface interativa esteja configurada. Para documentar a conversa, capture a primeira pergunta do mentor e a análise após informar o contexto. Oculte dados pessoais e credenciais.

## Como comparar dois casos

Veja o [exemplo comentado do Ubuntu](evidencias/ubuntu.md). Observe em que momento há informação suficiente para estimar a severidade.

| Painel Ubuntu com leitura pública confirmada | Impacto | Probabilidade | Severidade |
|---|---|---|---|
| Somente dados fictícios, sem outros efeitos | Baixo | Alta | Média |
| Cadastros pessoais sensíveis | Alto | Alta | Crítica |

A exposição é igual nos dois exemplos. O que muda é o dano possível. Se a única informação disponível for que o servidor está na internet, a classificação fica em aberto até esclarecer o que está acessível e para quem.

## Créditos e referências

O projeto mantém a persona de estudos, as demais skills e a base educacional do [DIO Agent original](https://github.com/digitalinnovationone/dio-agent). Consulte também o [guia de criação de skills](skills/README.md) e a [documentação de parâmetros do SQLite em Python](https://docs.python.org/3/library/sqlite3.html#how-to-use-placeholders-to-bind-values-in-sql-queries).
