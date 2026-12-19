from typing import Dict, List


def is_safe_state(
    allocation: List[List[int]],
    max_need: List[List[int]],
    available: List[int],
) -> Dict:
    n_proc = len(allocation)
    n_res = len(available)

    need = [
        [max_need[i][j] - allocation[i][j] for j in range(n_res)]
        for i in range(n_proc)
    ]
    work = list(available)
    finished = [False] * n_proc
    safe_sequence: List[str] = []

    while len(safe_sequence) < n_proc:
        progressed = False
        for i in range(n_proc):
            if not finished[i] and all(need[i][j] <= work[j] for j in range(n_res)):
                for j in range(n_res):
                    work[j] += allocation[i][j]
                finished[i] = True
                safe_sequence.append(f"P{i}")
                progressed = True
        if not progressed:
            break

    safe = len(safe_sequence) == n_proc
    return {
        "safe": safe,
        "safe_sequence": safe_sequence if safe else [],
        "need_matrix": need,
        "final_work": work,
    }