"""Validação de entrada de cada tool (baseline M1).

Nenhum argumento chega à lógica sem Pydantic. Nenhuma tool aceita dado de
criança/adolescente (nome, documento, foto, biometria, data de nascimento):
as tools só recebem termo de busca, categoria, tipo de serviço e data de
referência — por desenho, não há campo para dado pessoal.
"""

from __future__ import annotations

from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator

MAX_TEXTO = 200
MAX_LIMITE = 20

Categoria = Literal[
    "contexto", "prazo", "nivel_risco", "metodo", "requisito_geral", "privacidade", "responsabilidade", "tecnologia"
]
TipoServico = Literal[
    "loja_apps_sistema_operacional",
    "rede_social",
    "jogo_eletronico",
    "jogo_com_lootbox",
    "comercio_eletronico",
    "produto_ou_conteudo_proibido_menores",
    "servico_geral_baixo_risco",
]
NivelRisco = Literal["baixo", "moderado", "alto"]


def _sem_controle(v: str) -> str:
    v = v.strip()
    if not v:
        raise ValueError("não pode ser vazio")
    if any(ord(c) < 32 and c not in ("\t",) for c in v):
        raise ValueError("contém caracteres de controle")
    return v


class BuscaArgs(BaseModel):
    termo: str = Field(min_length=1, max_length=MAX_TEXTO)
    categoria: Categoria | None = None
    limite: int = Field(default=10, ge=1, le=MAX_LIMITE)

    @field_validator("termo")
    @classmethod
    def _termo(cls, v: str) -> str:
        return _sem_controle(v)


class ChecklistArgs(BaseModel):
    tipo_servico: TipoServico


class PrazosArgs(BaseModel):
    data_referencia: date | None = None

    @field_validator("data_referencia")
    @classmethod
    def _data(cls, v: date | None) -> date | None:
        if v is not None and not (date(2025, 1, 1) <= v <= date(2030, 12, 31)):
            raise ValueError("data_referencia fora da faixa 2025–2030")
        return v


class MetodosArgs(BaseModel):
    nivel_risco: NivelRisco | None = None
