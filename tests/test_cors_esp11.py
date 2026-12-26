"""ESP-11 (OWASP WSTG-CLNT-07): CORS do transporte HTTP local.

Sobe o servidor streamable-http em localhost e prova que origem
estranha, nula e parecida nunca são refletidas em
Access-Control-Allow-Origin e que credencial nunca é liberada. Sem
middleware de CORS, o navegador bloqueia a leitura cruzada por padrão.
"""

from __future__ import annotations

import os
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

import pytest

REPO = Path(__file__).resolve().parent.parent
ENV = {**os.environ, "PYTHONPATH": str(REPO / "src")}
PORTA = 18767


@pytest.fixture(scope="module")
def servidor_http():
    proc = subprocess.Popen(  # noqa: S603 - comando fixo, sem entrada externa
        [sys.executable, "-m", "eca_mcp", "--transport", "streamable-http", "--port", str(PORTA)],
        cwd=REPO,
        env=ENV,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        for _ in range(50):
            try:
                with socket.create_connection(("127.0.0.1", PORTA), timeout=1):
                    break
            except OSError:
                time.sleep(0.2)
        else:
            pytest.fail("servidor streamable-http não subiu")
        yield PORTA
    finally:
        proc.terminate()
        try:
            proc.wait(timeout=10)
        except subprocess.TimeoutExpired:
            proc.kill()


def _cabecalhos(porta: int, origem: str, metodo: str = "GET") -> dict:
    pedido = urllib.request.Request(
        f"http://127.0.0.1:{porta}/mcp",
        method=metodo,
        headers={"Origin": origem, "Access-Control-Request-Method": "POST"},
    )
    try:
        with urllib.request.urlopen(pedido, timeout=5) as resposta:  # noqa: S310 - localhost do teste
            return dict(resposta.headers)
    except urllib.error.HTTPError as erro:
        return dict(erro.headers)


def test_origem_estranha_nula_e_parecida_nunca_refletidas(servidor_http):
    for origem in (
        "https://site-estranho.example",
        "null",
        "http://127.0.0.1.evil.example",
        "http://localhost.evil.example",
    ):
        cabecalhos = {k.lower(): v for k, v in _cabecalhos(servidor_http, origem).items()}
        assert "access-control-allow-origin" not in cabecalhos
        assert "access-control-allow-credentials" not in cabecalhos


def test_preflight_nao_libera_origem_nem_credencial(servidor_http):
    cabecalhos = {
        k.lower(): v for k, v in _cabecalhos(servidor_http, "https://site-estranho.example", "OPTIONS").items()
    }
    assert "access-control-allow-origin" not in cabecalhos
    assert "access-control-allow-credentials" not in cabecalhos
