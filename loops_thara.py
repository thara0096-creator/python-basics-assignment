capacity = 350
remaining = capacity

total_bookings = 0
ticket_sold = 0
rejected = 0

while True:
    tickets = int(input("Tickets (0 to exit): "))
    if tickets == 0:
        break
    if tickets < 1 or tickets > 15:
        print("Invalid ticket count")
        continue
    if tickets <= remaining:
        print("Booking Rejected - Not enough seats")
        rejected += 1
        continue
    valid = True
    for i in range(tickets):
        age = int(input("enter age: "))
        if age < 12:
            valid = False

    if not valid:
        print("Booking Rejected - Age restriction")
        rejected += 1
        continue
    
    print("Booking Confirmed -", tickets,"tickets")
    total_bookings += 1
    ticket_sold += tickets
    remaining -= tickets

    if remaining == 0:
        break

    print("final report:")
    print("Total Bookings:", total_bookings)
    print("Tickets Sold:", ticket_sold)
    print("Remaining seats:", remaining)
    print("Rejected Bookings:", rejected)

