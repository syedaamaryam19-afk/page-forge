import json
from banker import is_safe_state
from paging import fifo_paging, lru_paging, optimal_paging


def main() -> None:
    reference_string = [7, 0, 1, 2, 0, 3, 0, 4, 2, 3, 0, 3, 2]
    frames = 3

    results = [
        fifo_paging(reference_string, frames),
        lru_paging(reference_string, frames),
        optimal_paging(reference_string, frames),
    ]

    print(f"=== PageForge: Virtual Memory Simulation (Frames={frames}) ===")
    print(f"Reference String: {reference_string}\n")
    for r in results:
        print(
            f"{r['algorithm']:<8} | Faults: {r['page_faults']:<2} | "
            f"Hits: {r['page_hits']:<2} | Hit Ratio: {r['hit_ratio']}%"
        )

    # Classic Banker's Algorithm example
    allocation = [
        [0, 1, 0],
        [2, 0, 0],
        [3, 0, 2],
        [2, 1, 1],
        [0, 0, 2],
    ]
    max_need = [
        [7, 5, 3],
        [3, 2, 2],
        [9, 0, 2],
        [2, 2, 2],
        [4, 3, 3],
    ]
    available = [3, 3, 2]

    banker_res = is_safe_state(allocation, max_need, available)
    print("\n=== Banker's Algorithm Safety Check ===")
    if banker_res["safe"]:
        print("State: SAFE | Sequence:", " -> ".join(banker_res["safe_sequence"]))
    else:
        print("State: UNSAFE (Deadlock risk)")

    with open("pageforge_report.json", "w", encoding="utf-8") as f:
        json.dump({"paging": results, "banker": banker_res}, f, indent=2)
    print("\nSaved pageforge_report.json")


if __name__ == "__main__":
    main()