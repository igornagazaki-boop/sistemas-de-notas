"""Módulo simples para cálculo de médias e verificação de aprovação.

Fornece:
- calcular_media(notas: list[float]) -> float
- verificar_aprovacao(nota: float, media_minima: float = 6.0) -> str

Implementação mínima pensada para satisfazer os testes em
`sistema de nota.py`.
"""

from __future__ import annotations

def calcular_media(notas: list[float]) -> float:
    if not notas:
        return 0.0
    return sum(notas) / len(notas)


def verificar_aprovacao(nota: float, media_minima: float = 6.0) -> str:
    return 'Aprovado' if nota >= media_minima else 'Reprovado'


__all__ = ["calcular_media", "verificar_aprovacao"]
