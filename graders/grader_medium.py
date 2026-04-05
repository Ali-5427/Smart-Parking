from env.models import State


def grade_medium(state: State) -> float:
    slot = None
    for s in state.available_slots:
        if s.slot_id == state.selected_slot_id:
            slot = s
            break

    if slot is None:
        return 0.0

    score = 0.0

    if slot.size == state.request.vehicle_size:
        score += 0.3

    if state.request.needs_ev_charging:
        if slot.ev_charging:
            score += 0.3
        else:
            score -= 0.2

    if state.request.prefers_covered and slot.covered:
        score += 0.2

    if state.request.vip_user:
        if slot.premium:
            score += 0.2
        else:
            score -= 0.1

    return round(max(min(score, 1.0), 0.0), 2)
