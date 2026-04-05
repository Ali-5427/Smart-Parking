from env.models import State


def grade_easy(state: State) -> float:
    slot = None
    for s in state.available_slots:
        if s.slot_id == state.selected_slot_id:
            slot = s
            break

    if slot is None:
        return 0.0

    score = 0.0

    if slot.size == state.request.vehicle_size:
        score += 0.6

    if state.request.prefers_covered and slot.covered:
        score += 0.2

    if state.request.prefers_near_exit and slot.near_exit:
        score += 0.2

    return round(min(score, 1.0), 2)
