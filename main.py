from hotel import Hotel, Room, Customer

def main():
    hotel = Hotel("Sunlight Hotel")

    # ოთახების შექმნა
    hotel.add_room(Room(101, "Single", 100, 1))
    hotel.add_room(Room(102, "Double", 150, 2))
    hotel.add_room(Room(201, "Suite", 250, 4))

    customer = Customer("Tata", 500)

    # თავისუფალი ოთახები
    print("Available rooms:")
    for room in hotel.show_available_rooms():
        print(room)

    # დაჯავშნა
    room_number = 102
    nights = 3

    if hotel.book_room_for_customer(customer, room_number, nights):
        print(f"Booking successful for Room {room_number}")
    else:
        print("Booking failed!")

    print(customer.show_booking_summary())

    # გაუქმება
    hotel.cancel_booking(customer, room_number)
    print("Booking cancelled.")
    print(customer.show_booking_summary())


if __name__ == "__main__":
    main()
