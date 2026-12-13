from __future__ import annotations

import json
from datetime import date

import pytest

from eca_mcp import tools as t
from eca_mcp.rate_limit import LIMITER
from eca_mcp.snapshot import CHECKLISTS, SnapshotStore, prazos, validar_snapshot
from eca_mcp.validation import BuscaArgs, ChecklistArgs, MetodosArgs, PrazosArgs


@pytest.fixture(autouse=True)
def _reset():
    LIMITER.reset()
    yield
    LIMITER.reset()


def _dados(texto: str) -> dict:
    assert texto.startswith("[DADOS DO GUIA ANPD/ECA DIGITAL")
    return json.loads(texto.split("\n", 1)[1])


def test_base_carrega_e_valida():
    store = SnapshotStore()
    assert validar_snapshot(store.dados) == []
    assert len(store.confirmados) == 35
    assert len(store.a_verificar) == 3


def test_todo_confirmado_tem_fonte_e_data():
    for r in SnapshotStore().confirmados:
        assert r["fonte_url"].startswith("https://")
        assert r["fonte_data"] >= "2026-12-09"
        assert r["versao"] == "2026.12.13"


def test_busca_lootbox():
    d = _dados(t.eca_buscar_requisito(BuscaArgs(termo="lootbox")))
    assert d["encontrados"] >= 1
    assert all(r["status"] == "confirmada" for r in d["registros"])


def test_busca_sem_acento():
    d = _dados(t.eca_buscar_requisito(BuscaArgs(termo="autodeclaracao")))
    assert d["encontrados"] >= 1


def test_busca_categoria():
    d = _dados(t.eca_buscar_requisito(BuscaArgs(termo="idade", categoria="metodo")))
    assert d["registros"] and all(r["categoria"] == "metodo" for r in d["registros"])


def test_busca_vazia_nao_quebra():
    d = _dados(t.eca_buscar_requisito(BuscaArgs(termo="xyzzy-inexistente")))
    assert d["encontrados"] == 0


def test_a_verificar_fora_da_busca():
    # "páginas"/"sanções" só existem em itens a_verificar — não voltam como fato.
    for termo in ("paginas", "sancoes especificas"):
        d = _dados(t.eca_buscar_requisito(BuscaArgs(termo=termo)))
        assert all(not r["id"].startswith("av-") for r in d["registros"])


@pytest.mark.parametrize("tipo", sorted(CHECKLISTS))
def test_checklist_todos_os_tipos(tipo):
    d = _dados(t.eca_checklist_servico(ChecklistArgs(tipo_servico=tipo)))
    assert d["itens"]
    assert all(i["status"] == "confirmada" and i["fonte_url"] for i in d["itens"])


def test_checklist_lootbox_alto_risco():
    d = _dados(t.eca_checklist_servico(ChecklistArgs(tipo_servico="jogo_com_lootbox")))
    assert d["nivel_risco"] == "alto"
    assert "risco-alto" in {i["id"] for i in d["itens"]}


def test_prazos_contagem():
    p = prazos(date(2026, 12, 13))
    assert p["prazo_adaptacao"] == "2027-03-17"
    assert p["inicio_fiscalizacao"] == "2027-03-18"
    assert p["dias_ate_adaptacao"] == 94
    assert p["dias_ate_fiscalizacao"] == 95


def test_prazos_tool_com_fontes():
    d = _dados(t.eca_prazos(PrazosArgs(data_referencia=date(2027, 3, 17))))
    assert d["dias_ate_adaptacao"] == 0
    assert d["fontes"]


def test_metodos_tres_e_riscos():
    d = _dados(t.eca_metodos_afericao(MetodosArgs(nivel_risco="alto")))
    assert len(d["metodos"]) == 3
    assert all(m["riscos_e_mitigacoes"] for m in d["metodos"])
    assert "obrigatória" in d["recomendacao"]


def test_metodos_baixo_risco_sem_coleta():
    d = _dados(t.eca_metodos_afericao(MetodosArgs(nivel_risco="baixo")))
    assert "Sem aferição" in d["recomendacao"]


def test_niveis_risco():
    d = _dados(t.eca_niveis_risco())
    ids = {r["id"] for r in d["registros"]}
    assert {"risco-baixo", "risco-moderado", "risco-alto"} <= ids


def test_requisitos_gerais_seis():
    d = _dados(t.eca_requisitos_gerais())
    assert len(d["registros"]) == 6


def test_cadeia_responsabilidade():
    d = _dados(t.eca_cadeia_responsabilidade())
    assert "sinal-de-idade" in {r["id"] for r in d["registros"]}


def test_base_info_rotula_a_verificar():
    d = _dados(t.eca_base_info())
    assert d["versao"] == "2026.12.13"
    assert len(d["a_verificar_nao_e_fato"]) == 3
    assert d["fontes"]


def test_rate_limit():
    for _ in range(120):
        t.eca_niveis_risco()
    assert "Limite" in t.eca_niveis_risco()
