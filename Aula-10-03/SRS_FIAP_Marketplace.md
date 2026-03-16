# Documento de Requisitos (SRS) - FIAP Marketplace

**Versão:** 1.0  
**Descrição:** Plataforma interna para comercialização de produtos artesanais entre alunos da FIAP.

## 1. Requisitos Funcionais

| ID | Nome | Descrição | Prioridade | Ator |
|---|---|---|---|---|
| RF-001 | Cadastro de Produto | O sistema deve permitir que o aluno cadastre 1 produto com foto, preço e descrição. | Alta | Aluno Vendedor |
| RF-002 | Busca por Categoria | O usuário deve conseguir filtrar produtos por pelo menos 5 categorias diferentes. | Média | Aluno Comprador |
| RF-003 | Avaliação do Vendedor | O comprador deve poder atribuir uma nota de 1 a 5 estrelas após a compra. | Baixa | Aluno Comprador |

## 2. Requisitos Não-Funcionais

### RNF-001 - Conformidade
- **Descrição:** O sistema deve garantir a privacidade dos dados conforme a LGPD.
- **Critério de Aceitação:** Termo de consentimento obrigatório no primeiro acesso.

### RNF-002 - Desempenho
- **Descrição:** O tempo de resposta da busca não deve ultrapassar 2 segundos.
- **Critério de Aceitação:** Média de 2s em testes com 100 usuários simultâneos.

