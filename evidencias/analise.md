# Revisão do login em SQLite

**Escopo.** Banco em memória, uma conta fictícia e execução local sem rede. A versão antiga da consulta está isolada em [test_antes_e_depois](../testes/test_login.py). A aplicação usa somente a versão corrigida.

**Evidência.** A consulta antiga concatenava o nome com o SQL. O apóstrofo legítimo em `D'Ávila` encerrava o literal de texto antes do esperado. O SQLite devolveu um erro de sintaxe. A causa é a possibilidade de a entrada modificar a estrutura da consulta, classificada como [CWE-89](https://cwe.mitre.org/data/definitions/89.html). O erro demonstra o problema com as aspas. Não houve demonstração de acesso indevido.

**Impacto baixo no laboratório.** A conta fictícia ficou inacessível na busca antiga, afetando a disponibilidade do login. Em uma aplicação real, uma consulta alterada poderia ainda expor registros, afetando a confidencialidade. Esta consulta de leitura não demonstrou alteração de dados.

**Probabilidade baixa de abuso externo.** Só o processo local acessa o banco. A falha de sintaxe com esse nome é reproduzível em toda execução.

**Severidade baixa** pela matriz local. Uma aplicação pública exigiria nova avaliação. A técnica [MITRE ATT&CK T1190](https://attack.mitre.org/techniques/T1190/) seria pertinente se alguém explorasse uma aplicação exposta para obter acesso inicial. O laboratório não atende a essa condição.

**Correção.** Em [app.py](../app.py), a busca usa um marcador `?` e passa o nome em uma tupla separada. O SQLite recebe o nome inteiro como valor. O programa compara a senha derivada com o resumo armazenado após localizar a conta.

**Validação.** A mesma conta passou a ser localizada e o login com a senha de teste funcionou. Senha incorreta e conta inexistente foram recusadas. O teste com um objeto simulado verifica se o texto SQL permanece fixo e se o valor segue separado. A revisão confirma a mitigação nesse ponto. O exemplo não cobre sessões, limitação de tentativas nem a segurança de um serviço em produção.

Veja a [saída dos testes](testes.txt). Esta é uma revisão técnica do exercício, sem transcrição de conversa com um modelo.
