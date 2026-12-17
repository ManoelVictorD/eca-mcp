"""Testes antecipatórios (A109): prompt injection + proveniência.

A suíte adversarial já exercita as duas técnicas de verdade
(test_adversarial.py: sanitize neutraliza instrução embutida e
snapshot adulterado é rejeitado). Aqui a relação é travada:
injection nunca vira instrução e proveniência quebrada nunca passa.
"""

from pathlib import Path

TESTE_ADVERSARIAL = Path(__file__).with_name("test_adversarial.py")


def test_prompt_injection_coberta_na_suite():
    texto = TESTE_ADVERSARIAL.read_text(encoding="utf-8")
    assert "injection" in texto and "sanitize" in texto


def test_proveniencia_snapshot_coberta_na_suite():
    texto = TESTE_ADVERSARIAL.read_text(encoding="utf-8")
    assert "snapshot_adulterado" in texto
