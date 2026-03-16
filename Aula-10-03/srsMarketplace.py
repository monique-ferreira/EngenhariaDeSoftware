from dataclasses import dataclass, field
from typing import List
from enum import Enum

class Prioridade(Enum):
    ALTA = "Alta"
    MEDIA = "Média"
    BAIXA = "Baixa"

@dataclass
class RequisitoFuncional:
    id: str
    nome: str
    descricao: str
    prioridade: Prioridade
    ator: str
    pre_condicao: str
    pos_condicao: str

@dataclass
class RequisitoNaoFuncional:
    id: str
    categoria: str 
    descricao: str
    criterio_aceitacao: str

def validar_requisito(rf: RequisitoFuncional) -> dict:
    """
    Parte 2: Analisa se o requisito funcional segue boas práticas de escrita.
    """
    resultados = {
        "id": rf.id,
        "desc_longa": len(rf.descricao) > 20,
        "tem_pre_condicao": rf.pre_condicao.strip() != "",
        "tem_metrica": any(char.isdigit() for char in rf.descricao)
    }
    return resultados

@dataclass
class SRS:
    projeto: str
    versao: str
    descricao: str
    requisitos_funcionais: List[RequisitoFuncional] = field(default_factory=list)
    requisitos_nao_funcionais: List[RequisitoNaoFuncional] = field(default_factory=list)

    def adicionar_rf(self, req: RequisitoFuncional):
        self.requisitos_funcionais.append(req)
        print(f"✅ RF '{req.id}' adicionado!")

    def adicionar_rnf(self, req: RequisitoNaoFuncional):
        self.requisitos_nao_funcionais.append(req)
        print(f"✅ RNF '{req.id}' adicionado!")

    # Parte 3: Desafio Extra - Exportar para Markdown
    def exportar_markdown(self):
        filename = f"SRS_{self.projeto.replace(' ', '_')}.md"
        with open(filename, "w", encoding="utf-8") as f:
            f.write(f"# Documento de Requisitos (SRS) - {self.projeto}\n\n")
            f.write(f"**Versão:** {self.versao}  \n")
            f.write(f"**Descrição:** {self.descricao}\n\n")
            
            f.write("## 1. Requisitos Funcionais\n\n")
            f.write("| ID | Nome | Descrição | Prioridade | Ator |\n")
            f.write("|---|---|---|---|---|\n")
            for rf in self.requisitos_funcionais:
                f.write(f"| {rf.id} | {rf.nome} | {rf.descricao} | {rf.prioridade.value} | {rf.ator} |\n")
            
            f.write("\n## 2. Requisitos Não-Funcionais\n\n")
            for rnf in self.requisitos_nao_funcionais:
                f.write(f"### {rnf.id} - {rnf.categoria}\n")
                f.write(f"- **Descrição:** {rnf.descricao}\n")
                f.write(f"- **Critério de Aceitação:** {rnf.criterio_aceitacao}\n\n")
        
        print(f"\n🚀 Arquivo '{filename}' gerado com sucesso!")

# ---- PARTE 1: Criando o SRS do FIAP Marketplace ----

srs_fiap = SRS(
    projeto="FIAP Marketplace",
    versao="1.0",
    descricao="Plataforma interna para comercialização de produtos artesanais entre alunos da FIAP."
)

# Adicionando Requisitos Funcionais
srs_fiap.adicionar_rf(RequisitoFuncional(
    id="RF-001",
    nome="Cadastro de Produto",
    descricao="O sistema deve permitir que o aluno cadastre 1 produto com foto, preço e descrição.",
    prioridade=Prioridade.ALTA,
    ator="Aluno Vendedor",
    pre_condicao="Usuário logado com RM ativo",
    pos_condicao="Produto visível na vitrine"
))

srs_fiap.adicionar_rf(RequisitoFuncional(
    id="RF-002",
    nome="Busca por Categoria",
    descricao="O usuário deve conseguir filtrar produtos por pelo menos 5 categorias diferentes.",
    prioridade=Prioridade.MEDIA,
    ator="Aluno Comprador",
    pre_condicao="Nenhuma",
    pos_condicao="Lista de produtos filtrada exibida"
))

srs_fiap.adicionar_rf(RequisitoFuncional(
    id="RF-003",
    nome="Avaliação do Vendedor",
    descricao="O comprador deve poder atribuir uma nota de 1 a 5 estrelas após a compra.",
    prioridade=Prioridade.BAIXA,
    ator="Aluno Comprador",
    pre_condicao="Compra finalizada com sucesso",
    pos_condicao="Média do vendedor atualizada"
))

# Adicionando Requisitos Não-Funcionais
srs_fiap.adicionar_rnf(RequisitoNaoFuncional(
    id="RNF-001",
    categoria="Conformidade",
    descricao="O sistema deve garantir a privacidade dos dados conforme a LGPD.",
    criterio_aceitacao="Termo de consentimento obrigatório no primeiro acesso."
))

srs_fiap.adicionar_rnf(RequisitoNaoFuncional(
    id="RNF-002",
    categoria="Desempenho",
    descricao="O tempo de resposta da busca não deve ultrapassar 2 segundos.",
    criterio_aceitacao="Média de 2s em testes com 100 usuários simultâneos."
))

# ---- Executando Validações e Exportação ----

print("\n--- Análise Crítica de Requisitos ---")
for rf in srs_fiap.requisitos_funcionais:
    validacao = validar_requisito(rf)
    status = "✅ OK" if all(list(validacao.values())[1:]) else "⚠️ MELHORAR"
    print(f"{rf.id}: {status} -> {validacao}")

srs_fiap.exportar_markdown()