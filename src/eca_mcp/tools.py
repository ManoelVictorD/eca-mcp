"""Implementações das tools MCP (lógica pura, sem acoplamento ao protocolo).

Validação (M1) chega pronta; aqui valem rate limit (M2), teto de resposta
(M3) e saída marcada como dado/sanitizada (M4). Conteúdo é dado, nunca
instrução. Nenhuma tool coleta dado de criança/adolescente.
"""

from __future__ import annotations

import json
from datetime import date

from .rate_limit import LIMITER, RateLimitError
from .sanitize import CABECALHO_DADOS, sanitize_obj, sanitize_text, wrap_dados
from .snapshot import RISCOS_POR_METODO, SnapshotStore, cortar_resposta, prazos, resumir_registro
from .validation import BuscaArgs, ChecklistArgs, MetodosArgs, PrazosArgs

_STORE: SnapshotStore | None = None
AVISO = "Orientação a partir do guia da ANPD (09/12/2026) — não é parecer jurídico. Confira a fonte de cada item."


def get_store() -> SnapshotStore:
    global _STORE
    if _STORE is None:
        _STORE = SnapshotStore()
    return _STORE


def _erro(tool: str, mensagem: str) -> str:
    return wrap_dados(json.dumps({"tool": tool, "erro": sanitize_text(mensagem)}, ensure_ascii=False, indent=2))


def _ok(tool: str, payload: dict) -> str:
    # sanitize_obj em tudo + teto contando o cabeçalho M4 (auditoria 13/12)
    texto = json.dumps(sanitize_obj({"tool": tool, **payload}), ensure_ascii=False, indent=2)
    return wrap_dados(cortar_resposta(texto, reservar=len(CABECALHO_DADOS.encode("utf-8")) + 1))


def _gate(tool: str) -> str | None:
    try:
        LIMITER.check(tool)
    except RateLimitError as e:
        return _erro(tool, str(e))
    return None


def eca_buscar_requisito(args: BuscaArgs) -> str:
    if erro := _gate("eca_buscar_requisito"):
        return erro
    store = get_store()
    achados = store.buscar(args.termo, categoria=args.categoria, limite=args.limite)
    return _ok(
        "eca_buscar_requisito",
        {
            "termo": sanitize_text(args.termo),
            "categoria": args.categoria,
            "encontrados": len(achados),
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            "registros": [resumir_registro(r) for r in achados],
        },
    )


def eca_checklist_servico(args: ChecklistArgs) -> str:
    if erro := _gate("eca_checklist_servico"):
        return erro
    store = get_store()
    cl = store.checklist(args.tipo_servico)
    if cl is None:
        return _erro("eca_checklist_servico", "tipo_servico desconhecido")
    return _ok("eca_checklist_servico", {"versao_base": store.dados.get("versao"), "aviso": AVISO, **cl})


def eca_prazos(args: PrazosArgs) -> str:
    if erro := _gate("eca_prazos"):
        return erro
    store = get_store()
    ref = args.data_referencia or date.today()
    fontes = [resumir_registro(r) for r in store.por_categoria("prazo")]
    return _ok(
        "eca_prazos", {"versao_base": store.dados.get("versao"), "aviso": AVISO, **prazos(ref), "fontes": fontes}
    )


def eca_metodos_afericao(args: MetodosArgs) -> str:
    if erro := _gate("eca_metodos_afericao"):
        return erro
    store = get_store()
    metodos = []
    for rid in ("metodo-verificacao", "metodo-estimativa", "metodo-inferencia"):
        r = store.por_id(rid)
        if r:
            metodos.append({**resumir_registro(r), "riscos_e_mitigacoes": RISCOS_POR_METODO[rid]})
    extras = [
        resumir_registro(store.por_id(i))
        for i in (
            "afericao-em-camadas",
            "estimativa-como-verificacao",
            "inferencia-so-complementar",
            "autodeclaracao-insuficiente",
            "documento-numero-insuficiente",
        )
        if store.por_id(i)
    ]
    recomendacao = {
        "baixo": "Sem aferição etária (risco-baixo); não coletar dado desnecessário.",
        "moderado": "Mecanismo proporcional ao risco; aferição se necessária às medidas de proteção.",
        "alto": "Verificação confiável obrigatória antes do acesso; estimativa só nas três condições.",
        None: "Escolha pelo nível de risco do serviço; combine em camadas, do menor impacto à privacidade.",
    }[args.nivel_risco]
    return _ok(
        "eca_metodos_afericao",
        {
            "nivel_risco": args.nivel_risco,
            "recomendacao": recomendacao,
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            "metodos": metodos,
            "regras_complementares": extras,
        },
    )


def eca_niveis_risco() -> str:
    if erro := _gate("eca_niveis_risco"):
        return erro
    store = get_store()
    return _ok(
        "eca_niveis_risco",
        {
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            "registros": [resumir_registro(r) for r in store.por_categoria("nivel_risco")],
        },
    )


def eca_requisitos_gerais() -> str:
    if erro := _gate("eca_requisitos_gerais"):
        return erro
    store = get_store()
    return _ok(
        "eca_requisitos_gerais",
        {
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            "registros": [resumir_registro(r) for r in store.por_categoria("requisito_geral")],
        },
    )


def eca_cadeia_responsabilidade() -> str:
    if erro := _gate("eca_cadeia_responsabilidade"):
        return erro
    store = get_store()
    return _ok(
        "eca_cadeia_responsabilidade",
        {
            "versao_base": store.dados.get("versao"),
            "aviso": AVISO,
            "registros": [resumir_registro(r) for r in store.por_categoria("responsabilidade")],
        },
    )


def eca_base_info() -> str:
    if erro := _gate("eca_base_info"):
        return erro
    return _ok("eca_base_info", get_store().info())
