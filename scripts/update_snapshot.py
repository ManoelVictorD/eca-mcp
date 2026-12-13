#!/usr/bin/env python3
"""Versiona a base: nova versão + diff contra a anterior (offline, assistido).

Uso: python scripts/update_snapshot.py --nova-versao AAAA.MM.DD --notas "..."
Edite data/snapshot.json antes (fonte+data por item; sem fonte confirmada,
status a_verificar), rode este script, depois check_data + sync_demo_data.
"""

from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from eca_mcp.snapshot import validar_snapshot  # noqa: E402


def _hash(registro: dict) -> str:
    return hashlib.sha256(json.dumps(registro, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description="Versiona a base do eca-mcp.")
    parser.add_argument("--nova-versao", required=True)
    parser.add_argument("--notas", default="")
    args = parser.parse_args()
    raiz = Path(__file__).resolve().parent.parent
    snap_path = raiz / "data" / "snapshot.json"
    meta_path = raiz / "data" / "snapshot.meta.json"
    dados = json.loads(snap_path.read_text(encoding="utf-8"))
    meta_antigo = json.loads(meta_path.read_text(encoding="utf-8"))
    antigos = {r["id"]: _hash(r) for r in dados["registros"]}
    # Diff é calculado contra os hashes guardados no meta anterior, se houver.
    hashes_antigos = meta_antigo.get("hashes", {})
    adicionados = sorted(set(antigos) - set(hashes_antigos)) if hashes_antigos else []
    removidos = sorted(set(hashes_antigos) - set(antigos)) if hashes_antigos else []
    alterados = sorted(i for i in set(antigos) & set(hashes_antigos) if antigos[i] != hashes_antigos[i])
    dados["versao"] = args.nova_versao
    for r in dados["registros"]:
        r["versao"] = args.nova_versao
    # Validar antes de gravar (auditoria 13/12) e hash DEPOIS do bump
    # de versão (antes, o diff seguinte marcava tudo como alterado).
    problemas = validar_snapshot(dados)
    if problemas:
        print("base inválida, nada gravado: " + "; ".join(problemas), file=sys.stderr)
        return 1
    antigos = {r["id"]: _hash(r) for r in dados["registros"]}
    por = collections.Counter(r["categoria"] for r in dados["registros"])
    meta = {
        **meta_antigo,
        "versao": args.nova_versao,
        "total_registros": len(dados["registros"]),
        "por_categoria": dict(sorted(por.items())),
        "confirmadas": sum(1 for r in dados["registros"] if r["status"] == "confirmada"),
        "a_verificar": sum(1 for r in dados["registros"] if r["status"] == "a_verificar"),
        "hashes": antigos,
        "diff": {
            "anterior": meta_antigo.get("versao"),
            "adicionados": adicionados,
            "alterados": alterados,
            "removidos": removidos,
            "notas": args.notas,
        },
    }
    for caminho, conteudo in ((snap_path, dados), (meta_path, meta)):
        tmp = caminho.with_suffix(".tmp")
        tmp.write_text(json.dumps(conteudo, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        os.replace(tmp, caminho)  # escrita atômica
    print(f"base versionada: {args.nova_versao} (+{len(adicionados)} ~{len(alterados)} -{len(removidos)})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
