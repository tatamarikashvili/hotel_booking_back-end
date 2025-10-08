import unittest
from hotel import Room, Customer, Hotel

class TestHotelBooking(unittest.TestCase):

    def setUp(self):
        self.hotel = Hotel("Test Hotel")
        self.room1 = Room(101, "Single", 100, 1)
        self.room2 = Room(102, "Double", 150, 2)
        self.hotel.add_room(self.room1)
        self.hotel.add_room(self.room2)
        self.customer = Customer("Tata", 500)

    def test_pay_for_booking(self):
        success = self.customer.pay_for_booking(200)
        self.assertTrue(success)
        self.assertEqual(self.customer.budget, 300)

    def test_booking_available_room(self):
        success = self.hotel.book_room_for_customer(self.customer, 101, 2)
        self.assertTrue(success)
        self.assertFalse(self.room1.is_available)
        self.assertIn(self.room1, self.customer.booked_rooms)

    def test_booking_unavailable_room(self):
        self.hotel.book_room_for_customer(self.customer, 101, 1)
        another_customer = Customer("Alice", 500)
        success = self.hotel.book_room_for_customer(another_customer, 101, 1)
        self.assertFalse(success)

    def test_cancel_booking(self):
        self.hotel.book_room_for_customer(self.customer, 101, 2)
        self.hotel.cancel_booking(self.customer, 101)
        self.assertTrue(self.room1.is_available)
        self.assertNotIn(self.room1, self.customer.booked_rooms)


if __name__ == "__main__":
    unittest.main()
