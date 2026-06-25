from dataclasses import dataclass


@dataclass
class Branch:
    branch_id: str
    is_open: bool
    services: set[str]
    current_queue: int
    staff_count: int
    avg_handle_minutes: int
    travel_minutes: int


def estimate_wait(branch: Branch) -> float:
    if branch.staff_count <= 0:
        return float("inf")
    return (branch.current_queue / branch.staff_count) * branch.avg_handle_minutes


def rank_branches(branches: list[Branch], required_service: str) -> list[dict]:
    ranked = []
    for branch in branches:
        if not branch.is_open or required_service not in branch.services:
            continue
        wait = estimate_wait(branch)
        load_penalty = 10 if branch.current_queue > branch.staff_count * 4 else 0
        score = wait + branch.travel_minutes + load_penalty
        ranked.append(
            {
                "branchId": branch.branch_id,
                "estimatedWaitMinutes": round(wait, 1),
                "travelMinutes": branch.travel_minutes,
                "score": round(score, 1),
            }
        )
    return sorted(ranked, key=lambda item: item["score"])
