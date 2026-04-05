from typing import List, Literal, Optional
from pydantic import BaseModel, Field


class ParkingSlot(BaseModel):
    slot_id: str = Field(..., description="Unique parking slot identifier")
    zone: str = Field(..., description="Parking zone name")
    floor: int = Field(..., description="Parking floor number")
    size: Literal["small", "medium", "large"] = Field(
        ..., description="Vehicle size supported by the slot"
    )
    covered: bool = Field(..., description="Whether the slot is covered")
    ev_charging: bool = Field(..., description="Whether EV charging is available")
    accessible: bool = Field(..., description="Whether the slot is accessible")
    near_exit: bool = Field(..., description="Whether the slot is near the exit")
    premium: bool = Field(..., description="Whether the slot is premium")


class ParkingRequest(BaseModel):
    request_id: str = Field(..., description="Unique parking request identifier")
    vehicle_type: Literal["car", "suv", "bike", "ev"] = Field(
        ..., description="Type of vehicle requesting parking"
    )
    vehicle_size: Literal["small", "medium", "large"] = Field(
        ..., description="Physical size of the vehicle"
    )
    needs_ev_charging: bool = Field(..., description="Whether EV charging is required")
    accessibility_required: bool = Field(
        ..., description="Whether an accessible slot is required"
    )
    prefers_covered: bool = Field(
        ..., description="Whether a covered slot is preferred"
    )
    prefers_near_exit: bool = Field(
        ..., description="Whether a slot near exit is preferred"
    )
    vip_user: bool = Field(..., description="Whether the user is VIP")
    duration_hours: int = Field(..., ge=1, description="Expected parking duration")
    urgency: Literal["low", "medium", "high"] = Field(
        ..., description="Urgency level of parking request"
    )


class Action(BaseModel):
    slot_id: str = Field(..., description="Selected parking slot ID")
    confirm: bool = Field(
        default=True,
        description="Whether to finalize the parking allocation",
    )
    reasoning_note: Optional[str] = Field(
        default=None,
        description="Optional short note explaining the allocation choice",
    )


class Observation(BaseModel):
    task_id: str = Field(..., description="Current task identifier")
    difficulty: Literal["easy", "medium", "hard"] = Field(
        ..., description="Task difficulty level"
    )
    request: ParkingRequest = Field(..., description="Current parking request")
    available_slots: List[ParkingSlot] = Field(
        ..., description="List of available parking slots"
    )
    step_count: int = Field(..., ge=0, description="Current step count")
    max_steps: int = Field(..., ge=1, description="Maximum steps allowed")
    message: str = Field(..., description="Instruction or feedback message")
    last_reward: float = Field(
        default=0.0,
        description="Reward received from previous action",
    )
    done: bool = Field(default=False, description="Whether episode is finished")


class State(BaseModel):
    task_id: str = Field(..., description="Current task identifier")
    difficulty: Literal["easy", "medium", "hard"] = Field(
        ..., description="Task difficulty level"
    )
    request: ParkingRequest = Field(..., description="Current parking request")
    available_slots: List[ParkingSlot] = Field(
        ..., description="Available parking slots in this episode"
    )
    step_count: int = Field(..., ge=0, description="Steps taken so far")
    max_steps: int = Field(..., ge=1, description="Maximum number of steps")
    selected_slot_id: Optional[str] = Field(
        default=None,
        description="Most recently selected slot ID",
    )
    allocation_confirmed: bool = Field(
        default=False,
        description="Whether allocation has been confirmed",
    )
    last_reward: float = Field(
        default=0.0,
        description="Most recent reward value",
    )
    done: bool = Field(default=False, description="Whether episode is complete")


class Reward(BaseModel):
    value: float = Field(..., description="Reward score for current step")
    reason: str = Field(..., description="Reason for the reward score")
