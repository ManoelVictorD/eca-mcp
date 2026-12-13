#!/usr/bin/env python3
"""Valida a base (esquema, fontes, datas, coerência do meta e dos checklists)."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from eca_mcp.snapshot import validar_snapshot  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Valida a base do eca-mcp.")
    parser.add_argument("--data-dir", default="data")
    args = parser.parse_args()
    data_dir = Path(args.data_dir)
    try:
        dados = json.loads((data_dir / "snapshot.json").read_text(encoding="utf-8"))
        meta = json.loads((data_dir / "snapshot.meta.json").read_text(encoding="utf-8"))
    except (FileNotFoundError, json.JSONDecodeError) as e:
        print(f"ERRO: {e}")
        return 1
    problemas = validar_snapshot(dados)
    if meta.get("versao") != dados.get("versao"):
        problemas.append("versão divergente entre snapshot e meta")
    if meta.get("total_registros") != len(dados.get("registros", [])):
        problemas.append("meta.total_registros diverge")
    for categoria, total in meta.get("por_categoria", {}).items():
        real = sum(1 for r in dados["registros"] if r.get("categoria") == categoria)
        if real != total:
            problemas.append(f"meta.por_categoria[{categoria}]={total}, real={real}")
    if problemas:
        print(f"base INVÁLIDA ({len(problemas)} problema(s)):")
        for p in problemas:
            print(f"  - {p}")
        return 1
    print(f"base OK: versão {dados['versao']}, {len(dados['registros'])} registros")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
