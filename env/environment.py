from typing import Tuple, Dict, Any

from env.models import (
    State,
    Observation,
    Action,
    Reward,
    ParkingSlot,
)
from env.data import (
    get_parking_slots,
    get_easy_request,
    get_medium_request,
    get_hard_request,
)


class SmartParkingEnv:
    def __init__(self, task_type: str = "easy"):
        self.task_type = task_type
        self.state: State | None = None

    # RESET

    def reset(self) -> Observation:
        if self.task_type == "easy":
            request = get_easy_request()
        elif self.task_type == "medium":
            request = get_medium_request()
        else:
            request = get_hard_request()

        slots = get_parking_slots()

        self.state = State(
            task_id=request.request_id,
            difficulty=self.task_type,
            request=request,
            available_slots=slots,
            step_count=0,
            max_steps=1,
            selected_slot_id=None,
            allocation_confirmed=False,
            last_reward=0.0,
            done=False,
        )

        return self._build_observation("Select the best parking slot.")

    # STEP

    def step(self, action: Action) -> Tuple[Observation, float, bool, Dict[str, Any]]:
        if self.state is None:
            raise ValueError("Environment not initialized. Call reset() first.")

        if self.state.done:
            return self._build_observation("Episode already finished."), 0.0, True, {}

        self.state.step_count += 1

        slot = self._find_slot(action.slot_id)

        if slot is None:
            reward = -1.0
            self.state.done = True
            return self._finalize(reward, "Invalid slot selected.")

        reward_obj = self._compute_reward(slot)

        self.state.selected_slot_id = slot.slot_id
        self.state.allocation_confirmed = action.confirm
        self.state.last_reward = reward_obj.value
        self.state.done = True

        return self._finalize(reward_obj.value, reward_obj.reason)

    # HELPERS

    def _find_slot(self, slot_id: str) -> ParkingSlot | None:
        for slot in self.state.available_slots:
            if slot.slot_id == slot_id:
                return slot
        return None

    def _compute_reward(self, slot: ParkingSlot) -> Reward:
        request = self.state.request
        score = 0.0
        reasons = []

        # Size match (important)
        if slot.size == request.vehicle_size:
            score += 0.3
            reasons.append("size match")

        # EV charging
        if request.needs_ev_charging:
            if slot.ev_charging:
                score += 0.2
                reasons.append("EV support")
            else:
                score -= 0.3
                reasons.append("missing EV")

        # Accessibility
        if request.accessibility_required:
            if slot.accessible:
                score += 0.2
                reasons.append("accessible")
            else:
                score -= 0.3
                reasons.append("not accessible")

        # Covered preference
        if request.prefers_covered and slot.covered:
            score += 0.1
            reasons.append("covered")

        # Near exit preference
        if request.prefers_near_exit and slot.near_exit:
            score += 0.1
            reasons.append("near exit")

        # VIP → premium preference
        if request.vip_user:
            if slot.premium:
                score += 0.1
                reasons.append("premium")
            else:
                score -= 0.1
                reasons.append("not premium")

        # Normalize
        score = max(min(score, 1.0), -1.0)

        return Reward(
            value=round(score, 2),
            reason=", ".join(reasons) if reasons else "basic selection",
        )

    def _build_observation(self, message: str) -> Observation:
        return Observation(
            task_id=self.state.task_id,
            difficulty=self.state.difficulty,
            request=self.state.request,
            available_slots=self.state.available_slots,
            step_count=self.state.step_count,
            max_steps=self.state.max_steps,
            message=message,
            last_reward=self.state.last_reward,
            done=self.state.done,
        )

    def _finalize(self, reward: float, message: str):
        obs = self._build_observation(message)
        return obs, reward, True, {}
