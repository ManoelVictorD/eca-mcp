"""Regressão AUD-04 23/12/2026: CLS de 0,304 em celular paisagem.

Causa provada: o aviso de carregamento ocupava espaço no topo do
conteúdo e era removido depois da busca dos dados, fazendo o hero
saltar para cima. Os cartões de ferramentas, os números do hero e o
resultado inicial da busca também só existiam depois do JavaScript.
O estado inicial completo passa a vir no HTML e o aviso de
carregamento vira selo flutuante, fora do fluxo do layout.
"""

from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
HTML = (RAIZ / "docs/index.html").read_text(encoding="utf-8")
CSS = (RAIZ / "docs/styles.css").read_text(encoding="utf-8")
APP = (RAIZ / "docs/app.js").read_text(encoding="utf-8")


def test_estado_inicial_presente_no_html_sem_javascript():
    assert HTML.count('class="cartao-tool"') == 8
    assert "eca_buscar_requisito" in HTML
    assert 'id="num-confirmados">35<' in HTML
    assert 'id="num-versao">2026.12.13<' in HTML
    assert 'value="lootbox"' in HTML
    assert 'class="item"' in HTML


def test_carregamento_fora_do_fluxo_sem_deslocar_layout():
    assert 'id="estado-carregando"' in HTML
    bloco = CSS.split(".estado-carregando{", 1)[1].split("}", 1)[0]
    assert "position:fixed" in bloco


def test_javascript_nao_duplica_cartoes_pre_renderizados():
    assert "grade.children.length" in APP
