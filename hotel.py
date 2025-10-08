import logging

# Logging კონფიგურაცია: ყველა ოპერაცია ჩაიწერება ფაილში
logging.basicConfig(
    filename='bookings.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)


class Room:
    """კლასი ერთი ოთახისთვის სასტუმროში"""

    def __init__(self, room_number: int, room_type: str, price_per_night: float, max_guests: int):
        self.room_number = room_number
        self.room_type = room_type
        self.price_per_night = price_per_night
        self.max_guests = max_guests
        self.is_available = True

    def book_room(self):
        """მინიშნება, რომ ოთახი დაჯავშნილია"""
        if self.is_available:
            self.is_available = False
            logging.info(f"Room {self.room_number} booked.")
        else:
            logging.warning(f"Attempted to book unavailable room {self.room_number}.")

    def release_room(self):
        """ოთახის გათავისუფლება"""
        self.is_available = True
        logging.info(f"Room {self.room_number} released.")

    def calculate_price(self, nights: int) -> float:
        """ანგარიშებს ფასს ღამეების მიხედვით"""
        return self.price_per_night * nights

    def __str__(self):
        status = "Available" if self.is_available else "Booked"
        return f"Room {self.room_number} ({self.room_type}) - {self.price_per_night}₾/night - {status}"


class Customer:
    """მომხმარებელი სასტუმროში"""

    def __init__(self, name: str, budget: float):
        self.name = name
        self.budget = budget
        self.booked_rooms = []

    def add_room(self, room: Room):
        self.booked_rooms.append(room)

    def remove_room(self, room: Room):
        if room in self.booked_rooms:
            self.booked_rooms.remove(room)

    def pay_for_booking(self, total_price: float) -> bool:
        if self.budget >= total_price:
            self.budget -= total_price
            logging.info(f"{self.name} paid {total_price}₾. Remaining budget: {self.budget}₾")
            return True
        logging.warning(f"{self.name} has insufficient budget for {total_price}₾")
        return False

    def show_booking_summary(self) -> str:
        summary = f"Booking summary for {self.name}:\n"
        total_cost = 0
        for room in self.booked_rooms:
            summary += f"- {room.room_type} Room {room.room_number}: {room.price_per_night}₾/night\n"
            total_cost += room.price_per_night
        summary += f"Total cost: {total_cost}₾\nRemaining budget: {self.budget}₾"
        return summary


class Hotel:
    """სასტუმროს მართვის მთავარი კლასი"""

    def __init__(self, name: str):
        self.name = name
        self.rooms = []
        self.bookings_log = []

    def add_room(self, room: Room):
        self.rooms.append(room)

    def show_available_rooms(self, room_type: str = None) -> list:
        available = [room for room in self.rooms if room.is_available]
        if room_type:
            available = [room for room in available if room.room_type.lower() == room_type.lower()]
        return available

    def calculate_total_booking(self, room_number: int, nights: int) -> float:
        for room in self.rooms:
            if room.room_number == room_number:
                return room.calculate_price(nights)
        return 0

    def book_room_for_customer(self, customer: Customer, room_number: int, nights: int) -> bool:
        room = next((r for r in self.rooms if r.room_number == room_number), None)
        if not room or not room.is_available:
            logging.warning(f"Room {room_number} not available or does not exist")
            return False

        total_price = room.calculate_price(nights)
        if customer.pay_for_booking(total_price):
            room.book_room()
            customer.add_room(room)
            self.log_booking(customer, room, total_price)
            return True
        return False

    def log_booking(self, customer: Customer, room: Room, total_price: float):
        log_entry = f"{customer.name} booked Room {room.room_number} ({room.room_type}) for {total_price}₾"
        self.bookings_log.append(log_entry)
        logging.info(log_entry)

    def cancel_booking(self, customer: Customer, room_number: int):
        room = next((r for r in self.rooms if r.room_number == room_number), None)
        if room and room in customer.booked_rooms:
            room.release_room()
            customer.remove_room(room)
            log_entry = f"{customer.name} canceled booking for Room {room.room_number}"
            self.bookings_log.append(log_entry)
            logging.info(log_entry)
            return True
        logging.warning(f"Cancel failed: Room {room_number} not booked by {customer.name}")
        return False
