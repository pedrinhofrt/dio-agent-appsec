# Fundamentos de segurança

Uma **vulnerabilidade** é uma fraqueza, como misturar texto digitado com
instruções SQL. Uma **ameaça** é algo que pode causar dano, como alguém
tentando acessar cadastros alheios. O **risco** combina a probabilidade de
isso acontecer com o impacto sobre o que queremos proteger.

## O que pode ser afetado

- **Confidencialidade** significa que só pessoas autorizadas veem os dados. Um extrato entregue ao cliente errado quebra essa garantia.
- **Integridade** significa que os dados permanecem corretos e só mudam com autorização. Pense em uma alteração indevida de saldo.
- **Disponibilidade** significa que o serviço está acessível quando necessário. Um banco indisponível pode impedir pagamentos.

## Matriz didática de risco

Estime o impacto pelo maior dano plausível no escopo. É baixo para efeito
reversível com dados fictícios, médio para perda limitada recuperável e alto
para exposição sensível, alteração crítica ou interrupção extensa.
A probabilidade é baixa quando há isolamento e acesso restrito, média quando
a entrada é alcançável com pré-condições e alta quando há acesso amplo e
poucas barreiras. Exposição sozinha não comprova uma falha.

| Impacto ↓ / Probabilidade → | Baixa | Média | Alta |
|---|---|---|---|
| Baixo | Baixa | Baixa | Média |
| Médio | Baixa | Média | Alta |
| Alto | Média | Alta | Crítica |

A célula indica a **severidade contextual** para priorizar a correção.
Esta escala local não calcula CVSS. Se um eixo for desconhecido, mantenha a
severidade indeterminada. Registre o motivo e a evidência necessária.

## Boas práticas

Separe dados de instruções com parâmetros. Limite permissões, valide entradas
conforme as regras da aplicação e mantenha componentes atualizados. Proteja
senhas com uma função de derivação apropriada e sal aleatório individual.
Remova segredos dos registros. Teste restaurações de backup e repita os testes
após mudanças. Um teste aprovado cobre apenas o comportamento exercitado.
