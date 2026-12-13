"""E2E MCP real — handshake com cliente oficial do SDK, stdio + Streamable HTTP."""

from __future__ import annotations

import json
import os
import socket
import subprocess
import sys
import time
from pathlib import Path

import pytest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client
from mcp.client.streamable_http import streamable_http_client

REPO = Path(__file__).resolve().parent.parent
ENV = {**os.environ, "PYTHONPATH": str(REPO / "src")}
FERRAMENTAS = {
    "eca_buscar_requisito",
    "eca_checklist_servico",
    "eca_prazos",
    "eca_metodos_afericao",
    "eca_niveis_risco",
    "eca_requisitos_gerais",
    "eca_cadeia_responsabilidade",
    "eca_base_info",
}


def _texto(result) -> str:
    return "\n".join(b.text for b in result.content if b.type == "text")


def _json(result) -> dict:
    texto = _texto(result)
    assert texto.startswith("[DADOS DO GUIA ANPD/ECA DIGITAL")
    return json.loads(texto.split("\n", 1)[1])


@pytest.mark.asyncio
async def test_e2e_stdio():
    params = StdioServerParameters(command=sys.executable, args=["-m", "eca_mcp", "--transport", "stdio"], env=ENV)
    async with stdio_client(params) as (leitura, escrita):
        async with ClientSession(leitura, escrita) as sessao:
            await sessao.initialize()
            lista = await sessao.list_tools()
            assert {t.name for t in lista.tools} == FERRAMENTAS
            # Nenhuma tool expõe campo para dado de criança/adolescente.
            for tool in lista.tools:
                props = set((tool.input_schema or {}).get("properties", {}))
                assert not props & {"nome", "cpf", "foto", "biometria", "data_nascimento", "idade"}
            dados = _json(await sessao.call_tool("eca_base_info", {}))
            assert dados["versao"] == "2026.12.13" and dados["confirmadas"] == 35
            dados = _json(await sessao.call_tool("eca_checklist_servico", {"tipo_servico": "jogo_com_lootbox"}))
            assert dados["nivel_risco"] == "alto" and dados["itens"]
            dados = _json(await sessao.call_tool("eca_prazos", {"data_referencia": "2026-12-13"}))
            assert dados["dias_ate_adaptacao"] == 94
            resultado = await sessao.call_tool("eca_checklist_servico", {"tipo_servico": "inexistente"})
            assert "Argumentos inválidos" in _texto(resultado)


@pytest.mark.asyncio
async def test_e2e_streamable_http():
    porta = 18766
    proc = subprocess.Popen(  # noqa: S603 — comando fixo, sem entrada externa
        [sys.executable, "-m", "eca_mcp", "--transport", "streamable-http", "--port", str(porta)],
        cwd=REPO,
        env=ENV,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(50):
            try:
                with socket.create_connection(("127.0.0.1", porta), timeout=1):
                    break
            except OSError:
                time.sleep(0.2)
        else:
            pytest.fail("servidor streamable-http não subiu")
        async with streamable_http_client(f"http://127.0.0.1:{porta}/mcp") as (leitura, escrita):
            async with ClientSession(leitura, escrita) as sessao:
                await sessao.initialize()
                assert {t.name for t in (await sessao.list_tools()).tools} == FERRAMENTAS
                dados = _json(await sessao.call_tool("eca_requisitos_gerais", {}))
                assert len(dados["registros"]) == 6
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()
