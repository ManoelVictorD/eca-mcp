"""Store da base versionada do Guia ANPD de Aferição de Idade / ECA Digital.

Somente leitura. Regra de procedência: item `a_verificar` NUNCA entra em
resposta como fato — consultas de conteúdo filtram só `confirmada`; a lista
de a_verificar só aparece, rotulada, em `info()`.
"""

from __future__ import annotations

import json
import unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

from .sanitize import sanitize_obj

MAX_RESPONSE_BYTES = 1_000_000
CATEGORIAS_VALIDAS = {
    "contexto",
    "prazo",
    "nivel_risco",
    "metodo",
    "requisito_geral",
    "privacidade",
    "responsabilidade",
    "tecnologia",
}
STATUS_VALIDOS = {"confirmada", "a_verificar"}
PRAZO_ADAPTACAO = date(2027, 3, 17)
INICIO_FISCALIZACAO = date(2027, 3, 18)

CHECKLISTS: dict[str, dict] = {
    "loja_apps_sistema_operacional": {
        "rotulo": "Loja de aplicativos / sistema operacional (1º nível)",
        "nivel_risco": "transversal",
        "itens": [
            "cadeia-dois-niveis",
            "sinal-de-idade",
            "divergencia-menor-idade",
            "req-interoperabilidade",
            "req-privacidade",
            "req-transparencia-auditabilidade",
            "prazo-adaptacao-2027-03-17",
        ],
        "nota": "Faz a aferição inicial e disponibiliza o sinal de idade aos demais fornecedores.",
    },
    "rede_social": {
        "rotulo": "Rede social (2º nível)",
        "nivel_risco": "moderado_a_alto",
        "itens": [
            "segundo-nivel-responsabilidade",
            "redes-sociais-16-18",
            "publicidade-perfilamento",
            "risco-moderado",
            "afericao-em-camadas",
            "divergencia-menor-idade",
            "req-transparencia-auditabilidade",
            "prazo-adaptacao-2027-03-17",
        ],
        "nota": "Conteúdo/funcionalidade proibida para menores atrai a verificação de alto risco nessa parte.",
    },
    "jogo_eletronico": {
        "rotulo": "Jogo eletrônico (sem lootbox)",
        "nivel_risco": "moderado",
        "itens": [
            "risco-moderado",
            "segundo-nivel-responsabilidade",
            "afericao-em-camadas",
            "req-inclusao",
            "req-privacidade",
            "prazo-adaptacao-2027-03-17",
        ],
        "nota": "Classificação indicativa, supervisão parental e segurança por padrão.",
    },
    "jogo_com_lootbox": {
        "rotulo": "Jogo eletrônico com caixas de recompensa (lootboxes)",
        "nivel_risco": "alto",
        "itens": [
            "risco-alto",
            "metodo-verificacao",
            "autodeclaracao-insuficiente",
            "estimativa-como-verificacao",
            "req-acuracia-robustez",
            "req-privacidade",
            "fiscalizacao-2027-03-18",
        ],
        "nota": "Lootbox é exemplo expresso de alto risco: verificação confiável antes do acesso.",
    },
    "comercio_eletronico": {
        "rotulo": "Comércio eletrônico (produtos em geral)",
        "nivel_risco": "moderado",
        "itens": [
            "risco-moderado",
            "segundo-nivel-responsabilidade",
            "sinal-de-idade",
            "req-proporcionalidade",
            "req-privacidade",
            "prazo-adaptacao-2027-03-17",
        ],
        "nota": "Produto proibido para menores eleva a parte correspondente a alto risco.",
    },
    "produto_ou_conteudo_proibido_menores": {
        "rotulo": "Produto/conteúdo legalmente proibido para crianças e adolescentes",
        "nivel_risco": "alto",
        "itens": [
            "risco-alto",
            "metodo-verificacao",
            "autodeclaracao-insuficiente",
            "documento-numero-insuficiente",
            "estimativa-como-verificacao",
            "inferencia-so-complementar",
            "req-acuracia-robustez",
            "req-privacidade",
            "fiscalizacao-2027-03-18",
        ],
        "nota": "Exemplos do guia: conteúdo pornográfico e comercialização de bebidas alcoólicas.",
    },
    "servico_geral_baixo_risco": {
        "rotulo": "Serviço digital geral de baixo risco",
        "nivel_risco": "baixo",
        "itens": ["risco-baixo", "req-proporcionalidade", "idade-nao-identidade", "avaliacao-risco-dimensoes"],
        "nota": "Sem aferição etária; documentar a avaliação de risco e manter as demais obrigações.",
    },
}

RISCOS_POR_METODO = {
    "metodo-verificacao": [
        "Coleta excessiva de documento/identidade se mal desenhada (mitigar: só atributo etário, eliminação imediata).",
        "Exclusão de quem não tem documento (mitigar: métodos alternativos — inclusão).",
    ],
    "metodo-estimativa": [
        "Erro perto do limiar etário (mitigar: buffer + etapa suplementar).",
        "Viés entre grupos e dado biométrico sensível (mitigar: métricas por grupo, eliminação imediata).",
    ],
    "metodo-inferencia": [
        "Exposição prolongada até concluir e tratamento excessivo (só complementar, nunca principal em alto risco).",
        "Perfilamento indevido (vedado uso secundário/publicitário).",
    ],
}


def _data_dir() -> Path:
    raiz = Path(__file__).resolve().parent.parent.parent / "data"
    if (raiz / "snapshot.json").exists():
        return raiz
    import sys

    instalado = Path(sys.prefix) / "share" / "eca-mcp" / "data"
    return instalado if (instalado / "snapshot.json").exists() else raiz


def _norm(texto: str) -> str:
    return unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()


def validar_registro(registro: dict) -> list[str]:
    if not isinstance(registro, dict):
        return ["registro não é um objeto JSON"]
    rid = registro.get("id", "?")
    problemas: list[str] = []
    for campo in ("id", "categoria", "titulo", "resumo", "fonte_nome", "fonte_data", "status", "versao"):
        if not registro.get(campo) or not isinstance(registro.get(campo), str):
            problemas.append(f"registro {rid}: campo obrigatório ausente ou inválido: {campo}")
    if registro.get("categoria") not in CATEGORIAS_VALIDAS:
        problemas.append(f"registro {rid}: categoria inválida: {registro.get('categoria')}")
    if registro.get("status") not in STATUS_VALIDOS:
        problemas.append(f"registro {rid}: status inválido: {registro.get('status')}")
    url = registro.get("fonte_url", "")
    # Auditoria 13/12: "https://" sem host passava; data 2026-99-99
    # passava (só formato); temas/tamanhos não eram validados e um
    # temas=123 derrubava buscar() com TypeError.
    url_ok = isinstance(url, str) and urlparse(url).scheme == "https" and bool(urlparse(url).netloc)
    if registro.get("status") == "confirmada" and not url_ok:
        problemas.append(f"registro {rid}: confirmada exige fonte_url HTTPS com host")
    if url and not url_ok:
        problemas.append(f"registro {rid}: fonte_url deve ser HTTPS com host")
    try:
        date.fromisoformat(str(registro.get("fonte_data", "")))
    except ValueError:
        problemas.append(f"registro {rid}: fonte_data não é uma data real AAAA-MM-DD")
    temas = registro.get("temas", [])
    if not isinstance(temas, list) or len(temas) > 20 or any(not isinstance(t, str) or len(t) > 80 for t in temas):
        problemas.append(f"registro {rid}: temas deve ser lista de até 20 textos curtos")
    for campo, teto in (("titulo", 300), ("resumo", 4000), ("fonte_nome", 200), ("id", 100)):
        valor = registro.get(campo)
        if isinstance(valor, str) and len(valor) > teto:
            problemas.append(f"registro {rid}: {campo} acima de {teto} caracteres")
    return problemas


def validar_snapshot(dados: dict) -> list[str]:
    if not isinstance(dados, dict):
        return ["snapshot não é um objeto JSON"]
    problemas: list[str] = []
    if dados.get("formato") != "eca-mcp-base/1":
        problemas.append(f"formato desconhecido: {dados.get('formato')}")
    if not dados.get("versao"):
        problemas.append("base sem versao")
    registros = dados.get("registros")
    if not isinstance(registros, list) or not registros:
        return problemas + ["base sem registros"]
    ids = [r.get("id") for r in registros if isinstance(r, dict)]
    if len(ids) != len(set(ids)):
        problemas.append("ids duplicados na base")
    for registro in registros:
        problemas.extend(validar_registro(registro))
    confirmados = {r["id"] for r in registros if isinstance(r, dict) and r.get("status") == "confirmada"}
    for tipo, cl in CHECKLISTS.items():
        for item in cl["itens"]:
            if item not in confirmados:
                problemas.append(f"checklist {tipo}: item não confirmado/inexistente: {item}")
    return problemas


class SnapshotStore:
    def __init__(self, data_dir: Path | None = None) -> None:
        self.data_dir = data_dir or _data_dir()
        for nome in ("snapshot.json", "snapshot.meta.json"):
            if (self.data_dir / nome).stat().st_size > 5_000_000:
                raise ValueError(f"base inválida: {nome} acima do teto de 5 MB")
        with open(self.data_dir / "snapshot.json", encoding="utf-8") as f:
            self.dados: dict = json.load(f)
        with open(self.data_dir / "snapshot.meta.json", encoding="utf-8") as f:
            self.meta: dict = json.load(f)
        if not isinstance(self.meta, dict):
            raise ValueError("base inválida: snapshot.meta.json não é um objeto JSON")
        problemas = validar_snapshot(self.dados)
        if problemas:
            raise ValueError("base inválida: " + "; ".join(problemas))
        self.registros: list[dict] = self.dados["registros"]
        self.confirmados = [r for r in self.registros if r["status"] == "confirmada"]
        self.a_verificar = [r for r in self.registros if r["status"] == "a_verificar"]
        self._por_id = {r["id"]: r for r in self.confirmados}

    def buscar(self, termo: str, categoria: str | None = None, limite: int = 10) -> list[dict]:
        termo_norm = _norm(termo.strip())
        if not termo_norm:
            return []  # auditoria 13/12: emoji/CJK normalizava p/ vazio e casava tudo
        achados = []
        for r in self.confirmados:
            if categoria and r["categoria"] != categoria:
                continue
            temas = r.get("temas") if isinstance(r.get("temas"), list) else []
            hay = _norm(" ".join([r["titulo"], r["resumo"], r["fonte_nome"], " ".join(str(t) for t in temas)]))
            if termo_norm in hay:
                achados.append(r)
        return achados[:limite]

    def por_categoria(self, categoria: str) -> list[dict]:
        return [r for r in self.confirmados if r["categoria"] == categoria]

    def por_id(self, rid: str) -> dict | None:
        return self._por_id.get(rid)

    def checklist(self, tipo_servico: str) -> dict | None:
        cl = CHECKLISTS.get(tipo_servico)
        if cl is None:
            return None
        return {
            "tipo_servico": tipo_servico,
            "rotulo": cl["rotulo"],
            "nivel_risco": cl["nivel_risco"],
            "nota": cl["nota"],
            "itens": [resumir_registro(self._por_id[i]) for i in cl["itens"]],
        }

    def info(self) -> dict:
        # sanitize_obj: nenhum campo sai cru (auditoria 13/12, M4)
        return sanitize_obj(
            {
                "versao": self.dados.get("versao"),
                "gerado_em": self.dados.get("gerado_em"),
                "formato": self.dados.get("formato"),
                "total_registros": len(self.registros),
                "confirmadas": len(self.confirmados),
                "por_categoria": self.meta.get("por_categoria", {}),
                "fontes": self.meta.get("fontes", []),
                "diff": self.meta.get("diff", {}),
                "a_verificar_nao_e_fato": [
                    {"id": r["id"], "titulo": r["titulo"], "motivo": r["resumo"]} for r in self.a_verificar
                ],
                "aviso": self.dados.get("aviso"),
            }
        )


def prazos(data_referencia: date) -> dict:
    return {
        "data_referencia": data_referencia.isoformat(),
        "prazo_adaptacao": PRAZO_ADAPTACAO.isoformat(),
        "dias_ate_adaptacao": (PRAZO_ADAPTACAO - data_referencia).days,
        "inicio_fiscalizacao": INICIO_FISCALIZACAO.isoformat(),
        "dias_ate_fiscalizacao": (INICIO_FISCALIZACAO - data_referencia).days,
        "marcos": [
            {"data": "2026-03-17", "fato": "ECA Digital (Lei 15.211/2025) em vigor (um ano antes de 17/03/2027)."},
            {"data": "2026-12-09", "fato": "ANPD publica o Guia Orientativo de Aferição de Idade."},
            {"data": "2027-03-17", "fato": "Fim do período de adaptação às orientações do guia."},
            {"data": "2027-03-18", "fato": "Início da fiscalização dos mecanismos, com o guia como referência."},
        ],
        "observacao": "Monitoramento das demais obrigações do Estatuto já está em curso.",
    }


def resumir_registro(registro: dict) -> dict:
    out = {}
    campos = (
        "id",
        "categoria",
        "titulo",
        "resumo",
        "temas",
        "fonte_nome",
        "fonte_url",
        "fonte_data",
        "status",
        "versao",
    )
    for campo in campos:
        if campo in registro and registro[campo] not in (None, "", [], {}):
            valor = registro[campo]
            out[campo] = sanitize_obj(valor)
    return out


def cortar_resposta(texto: str, reservar: int = 0) -> str:
    encoded = texto.encode("utf-8")
    if len(encoded) + reservar <= MAX_RESPONSE_BYTES:
        return texto
    sufixo = "\n\n[resposta cortada no teto de 1 MB (M3)]"
    orcamento = MAX_RESPONSE_BYTES - reservar - len(sufixo.encode("utf-8"))
    return encoded[:orcamento].decode("utf-8", errors="ignore") + sufixo
