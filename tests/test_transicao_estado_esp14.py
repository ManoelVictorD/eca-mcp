"""ESP-14 (ISTQB 4.2.4): estados do balde de chamadas por ferramenta.

Estados: com fichas, no limite recusando e recuperado após a janela.
Cobertura: 5 de 5 transições do modelo (consumir até o limite, recusar
no limite, ferramenta vizinha intacta, recuperar após a janela e
reiniciar limpando os contadores). O relógio é controlado pelo teste
para a janela de um minuto não virar espera real.
"""

import pytest

from eca_mcp import rate_limit
from eca_mcp.rate_limit import RateLimiter, RateLimitError


def test_balde_esvazia_recusa_e_recupera_apos_a_janela(monkeypatch):
    agora = [1000.0]
    monkeypatch.setattr(rate_limit.time, "monotonic", lambda: agora[0])
    limitador = RateLimiter(limite=3, janela=60.0)
    for _ in range(3):
        limitador.check("eca_prazos")
    with pytest.raises(RateLimitError):
        limitador.check("eca_prazos")
    # A ferramenta vizinha tem balde próprio e não herdou a recusa.
    limitador.check("eca_base_info")
    agora[0] += 61.0
    limitador.check("eca_prazos")


def test_reiniciar_limpa_os_contadores(monkeypatch):
    agora = [2000.0]
    monkeypatch.setattr(rate_limit.time, "monotonic", lambda: agora[0])
    limitador = RateLimiter(limite=1, janela=60.0)
    limitador.check("eca_prazos")
    with pytest.raises(RateLimitError):
        limitador.check("eca_prazos")
    limitador.reset()
    limitador.check("eca_prazos")
