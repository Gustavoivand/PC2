from __future__ import annotations

from dataclasses import dataclass
from typing import List, Sequence, Tuple


def validate_one_line_permutation(p: Sequence[int]) -> None:
    """Raise ValueError if p is not a permutation of 1..N."""
    n = len(p)
    if sorted(p) != list(range(1, n + 1)):
        raise ValueError("La entrada no es una permutación válida de 1..N.")


def cycles_from_one_line(p: Sequence[int]) -> List[List[int]]:
    """
    Decomposición en ciclos de la permutación p (notación de una línea),
    interpretando p como función i -> p[i-1].
    """
    validate_one_line_permutation(p)
    n = len(p)
    visited = [False] * (n + 1)
    cycles: List[List[int]] = []

    for i in range(1, n + 1):
        if visited[i]:
            continue
        cur = i
        cyc: List[int] = []
        while not visited[cur]:
            visited[cur] = True
            cyc.append(cur)
            cur = p[cur - 1]
        cycles.append(cyc)

    return cycles


def rotate_cycle_min_first(cyc: Sequence[int]) -> List[int]:
    """Rotate a cycle so that its minimum element is first."""
    m = min(cyc)
    idx = list(cyc).index(m)
    return list(cyc[idx:]) + list(cyc[:idx])


def foata_encode(p: Sequence[int]) -> List[int]:
    """
    Foata's representation (encode):
    1) cycle decomposition
    2) rotate each cycle to start at its minimum (leader)
    3) order cycles by leader descending
    4) concatenate
    """
    cycles = cycles_from_one_line(p)
    canon = [rotate_cycle_min_first(c) for c in cycles]
    canon.sort(key=lambda c: c[0], reverse=True)

    word: List[int] = []
    for c in canon:
        word.extend(c)
    return word


def left_to_right_minima_positions(word: Sequence[int]) -> List[int]:
    """Return indices (0-based) where a new left-to-right minimum occurs."""
    pos: List[int] = []
    cur_min = float("inf")
    for i, x in enumerate(word):
        if x < cur_min:
            pos.append(i)
            cur_min = x
    return pos


def foata_decode(word: Sequence[int]) -> List[int]:
    """
    Decode Foata representation back to a one-line permutation p[1..N].
    Assumes word is a permutation of 1..N.
    """
    validate_one_line_permutation(word)
    n = len(word)

    cuts = left_to_right_minima_positions(word) + [n]
    blocks: List[List[int]] = []
    for a, b in zip(cuts, cuts[1:]):
        blocks.append(list(word[a:b]))

    p = [0] * n
    for block in blocks:
        t = len(block)
        for i in range(t - 1):
            p[block[i] - 1] = block[i + 1]
        p[block[-1] - 1] = block[0]

    return p


def permutation_to_cycle_string(p: Sequence[int]) -> str:
    """Pretty print cycles."""
    cycles = cycles_from_one_line(p)
    return " ".join("(" + " ".join(map(str, c)) + ")" for c in cycles)


def main() -> None:
    # Ejemplo del capítulo
    p = [9, 14, 4, 1, 12, 2, 10, 13, 5, 6, 11, 3, 8, 15, 7]

    print("Permutación p (una línea):")
    print(p)
    print("\nCiclos (una descomposición):")
    print(permutation_to_cycle_string(p))

    w = foata_encode(p)
    print("\nFoata(p) (palabra):")
    print(w)

    p_rec = foata_decode(w)
    print("\nDecode(Foata(p)):")
    print(p_rec)

    print("\n¿Reconstrucción correcta?", p_rec == p)

    # Test rápido adicional (opcional): validar que decode(encode(p)) = p
    # para algunas permutaciones pequeñas.
    for test in (
        [1],
        [2, 1],
        [2, 3, 1],
        [3, 1, 4, 2],
        [4, 1, 2, 3],
    ):
        w_test = foata_encode(test)
        back = foata_decode(w_test)
        assert back == test, (test, w_test, back)

    print("\nTests pequeños OK.")


if __name__ == "__main__":
    main()
