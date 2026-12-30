import unittest
from booking_demo import DemoStorage, book_appointment, quote

class BookingTests(unittest.TestCase):
    def test_quote_discount(self):
        self.assertEqual(quote("relax", 10), 1800)

    def test_booking_confirmation(self):
        storage = DemoStorage()
        message = book_appointment(storage, "stretch", "11:00", 10)
        self.assertIn("2700", message)
        self.assertEqual(storage.bookings["11:00"].amount, 2700)

    def test_duplicate_slot(self):
        storage = DemoStorage()
        book_appointment(storage, "relax", "10:00")
        with self.assertRaises(ValueError):
            book_appointment(storage, "stretch", "10:00")

    def test_invalid_service(self):
        with self.assertRaises(ValueError):
            quote("unknown")
