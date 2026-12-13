from __future__ import annotations

import pytest
from pydantic import ValidationError

from eca_mcp.validation import BuscaArgs, ChecklistArgs, MetodosArgs, PrazosArgs


@pytest.mark.parametrize(
    "kwargs",
    [
        {"termo": ""},
        {"termo": "   "},
        {"termo": "x" * 201},
        {"termo": "a\x00b"},
        {"termo": "idade", "categoria": "inexistente"},
        {"termo": "idade", "limite": 0},
        {"termo": "idade", "limite": 21},
        {"termo": "idade", "limite": -1},
    ],
)
def test_busca_invalida(kwargs):
    with pytest.raises(ValidationError):
        BuscaArgs(**kwargs)


@pytest.mark.parametrize("tipo", ["", "cassino", "REDE_SOCIAL", "rede-social", None, 42])
def test_checklist_invalido(tipo):
    with pytest.raises(ValidationError):
        ChecklistArgs(tipo_servico=tipo)


@pytest.mark.parametrize("risco", ["altissimo", "", "ALTO", 1])
def test_metodos_invalido(risco):
    with pytest.raises(ValidationError):
        MetodosArgs(nivel_risco=risco)


@pytest.mark.parametrize("data", ["2024-12-31", "2031-01-01", "17/03/2027", "amanha"])
def test_prazos_data_invalida(data):
    with pytest.raises(ValidationError):
        PrazosArgs(data_referencia=data)


def test_sem_campo_para_dado_de_crianca():
    # Por desenho: nenhum modelo aceita nome/documento/foto/biometria/nascimento.
    for modelo in (BuscaArgs, ChecklistArgs, MetodosArgs, PrazosArgs):
        campos = set(modelo.model_fields)
        assert not campos & {"nome", "cpf", "rg", "foto", "biometria", "data_nascimento", "idade", "documento"}
