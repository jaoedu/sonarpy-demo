from typing import Iterable, Tuple

def add(a: float, b: float) -> float:
    """Soma dois números."""
    return a + b

def divide(a: float, b: float) -> float:
    """Divide a por b. (Propositalmente sem checar divisão por zero.)"""
    return a / b  # Sonar deve sinalizar risco se b == 0

def factorial(n: int) -> int:
    """Cálculo fatorial (recursivo, sem validação — exemplo de smell)."""
    if n == 0:
        return 1
    # Sem checar n < 0 ou tipos indevidos; pode causar recursão profunda.
    return n * factorial(n - 1)

def compute_stats(nums: Iterable[float]) -> Tuple[float, float]:
    """Retorna (média, máximo) — pouco robusto para lista vazia (exemplo)."""
    data = list(nums)
    mean = sum(data) / len(data)  # possível ZeroDivisionError se vazia
    maxv = max(data)
    return mean, maxv
