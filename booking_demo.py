"""Synthetic Graphify demo. No real clients, prices, or integrations."""
from dataclasses import dataclass

SERVICES = {"relax": 2000, "stretch": 3000}


def quote(service: str, discount_percent: int = 0) -> int:
    if service not in SERVICES:
        raise ValueError("Unknown demo service")
    if not 0 <= discount_percent <= 50:
        raise ValueError("Invalid discount")
    return SERVICES[service] * (100 - discount_percent) // 100


@dataclass(frozen=True)
class Booking:
    service: str
    slot: str
    amount: int


class DemoStorage:
    def __init__(self):
        self.bookings: dict[str, Booking] = {}

    def is_available(self, slot: str) -> bool:
        return slot not in self.bookings

    def save(self, booking: Booking) -> None:
        if not self.is_available(booking.slot):
            raise ValueError("Slot already booked")
        self.bookings[booking.slot] = booking


def confirmation(booking: Booking) -> str:
    return f"DEMO: {booking.service} at {booking.slot}, total {booking.amount}"


def book_appointment(storage: DemoStorage, service: str, slot: str, discount_percent: int = 0) -> str:
    if not storage.is_available(slot):
        raise ValueError("Slot already booked")
    amount = quote(service, discount_percent)
    booking = Booking(service, slot, amount)
    storage.save(booking)
    return confirmation(booking)


if __name__ == "__main__":
    print(book_appointment(DemoStorage(), "relax", "10:00", 10))
