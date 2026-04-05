from typing import List
from env.models import ParkingSlot, ParkingRequest


# Parking Slots (Fixed dataset)


def get_parking_slots() -> List[ParkingSlot]:
    return [
        ParkingSlot(
            slot_id="A1",
            zone="A",
            floor=1,
            size="small",
            covered=True,
            ev_charging=False,
            accessible=False,
            near_exit=True,
            premium=False,
        ),
        ParkingSlot(
            slot_id="A2",
            zone="A",
            floor=1,
            size="medium",
            covered=True,
            ev_charging=True,
            accessible=False,
            near_exit=True,
            premium=True,
        ),
        ParkingSlot(
            slot_id="B1",
            zone="B",
            floor=2,
            size="large",
            covered=False,
            ev_charging=False,
            accessible=True,
            near_exit=False,
            premium=False,
        ),
        ParkingSlot(
            slot_id="B2",
            zone="B",
            floor=2,
            size="medium",
            covered=False,
            ev_charging=True,
            accessible=False,
            near_exit=False,
            premium=False,
        ),
        ParkingSlot(
            slot_id="C1",
            zone="C",
            floor=3,
            size="large",
            covered=True,
            ev_charging=True,
            accessible=True,
            near_exit=False,
            premium=True,
        ),
        ParkingSlot(
            slot_id="C2",
            zone="C",
            floor=3,
            size="small",
            covered=False,
            ev_charging=False,
            accessible=False,
            near_exit=False,
            premium=False,
        ),
    ]


# Task Requests
def get_easy_request() -> ParkingRequest:
    return ParkingRequest(
        request_id="T1",
        vehicle_type="car",
        vehicle_size="small",
        needs_ev_charging=False,
        accessibility_required=False,
        prefers_covered=True,
        prefers_near_exit=True,
        vip_user=False,
        duration_hours=2,
        urgency="low",
    )


def get_medium_request() -> ParkingRequest:
    return ParkingRequest(
        request_id="T2",
        vehicle_type="ev",
        vehicle_size="medium",
        needs_ev_charging=True,
        accessibility_required=False,
        prefers_covered=True,
        prefers_near_exit=False,
        vip_user=True,
        duration_hours=4,
        urgency="medium",
    )


def get_hard_request() -> ParkingRequest:
    return ParkingRequest(
        request_id="T3",
        vehicle_type="suv",
        vehicle_size="large",
        needs_ev_charging=True,
        accessibility_required=True,
        prefers_covered=True,
        prefers_near_exit=True,
        vip_user=True,
        duration_hours=6,
        urgency="high",
    )
