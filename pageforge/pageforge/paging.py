from collections import deque
from typing import Dict, List


def _result(algo: str, ref: List[int], frames: int, faults: int, history: List[Dict]) -> Dict:
    total = len(ref)
    hits = total - faults
    return {
        "algorithm": algo,
        "frames": frames,
        "total_references": total,
        "page_faults": faults,
        "page_hits": hits,
        "hit_ratio": round((hits / total) * 100.0, 2) if total else 0.0,
        "history": history,
    }


def fifo_paging(reference: List[int], frame_count: int) -> Dict:
    if frame_count <= 0:
        raise ValueError("frame_count must be positive")
    frames: List[int] = []
    order: deque[int] = deque()
    faults = 0
    history: List[Dict] = []

    for page in reference:
        hit = page in frames
        if not hit:
            faults += 1
            if len(frames) < frame_count:
                frames.append(page)
            else:
                evict = order.popleft()
                idx = frames.index(evict)
                frames[idx] = page
            order.append(page)
        history.append({"page": page, "hit": hit, "frames": list(frames)})

    return _result("FIFO", reference, frame_count, faults, history)


def lru_paging(reference: List[int], frame_count: int) -> Dict:
    if frame_count <= 0:
        raise ValueError("frame_count must be positive")
    frames: List[int] = []
    last_used: Dict[int, int] = {}
    faults = 0
    history: List[Dict] = []

    for step, page in enumerate(reference):
        hit = page in frames
        if not hit:
            faults += 1
            if len(frames) < frame_count:
                frames.append(page)
            else:
                evict = min(frames, key=lambda p: last_used[p])
                idx = frames.index(evict)
                frames[idx] = page
        last_used[page] = step
        history.append({"page": page, "hit": hit, "frames": list(frames)})

    return _result("LRU", reference, frame_count, faults, history)


def optimal_paging(reference: List[int], frame_count: int) -> Dict:
    if frame_count <= 0:
        raise ValueError("frame_count must be positive")
    frames: List[int] = []
    faults = 0
    history: List[Dict] = []

    for step, page in enumerate(reference):
        hit = page in frames
        if not hit:
            faults += 1
            if len(frames) < frame_count:
                frames.append(page)
            else:
                future = reference[step + 1 :]
                evict = max(
                    frames,
                    key=lambda p: future.index(p) if p in future else float("inf"),
                )
                idx = frames.index(evict)
                frames[idx] = page
        history.append({"page": page, "hit": hit, "frames": list(frames)})

    return _result("Optimal", reference, frame_count, faults, history)