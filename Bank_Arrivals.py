
# Linear Congruential Generator (LCG)

class LCG:

    def __init__(self, seed):
        self.x = seed
        self.a = 1664525
        self.c = 1013904223
        self.m = 2**32

    def generate(self):
        self.x = (self.a * self.x + self.c) % self.m
        return self.x / self.m


# Determine interarrival time

def get_interarrival_time(rn):

    if rn < 0.15:
        return 0
    elif rn < 0.40:
        return 1
    elif rn < 0.65:
        return 2
    else:
        return 3


# Determine service type

def get_service_type(rn):

    if rn < 0.30:
        return "Account Service"
    else:
        return "Deposit/Withdraw"


# Route customer to the correct channel

def route_customer(service_type, drive_in_waiting):

    if service_type == "Account Service":
        return "Customer Service Employee"

    elif drive_in_waiting < 2:
        return "Drive-in Teller"

    else:
        return "Inside Teller"


# Generate calendar table

def generate_calendar_table():

    generator = LCG(42)
    arrival_time = 0

    print("Customer | Arrival RN | Interarrival | Arrival Time | Service RN | Service Type")
    print("-" * 90)

    for customer in range(1, 11):

        if customer == 1:
            arrival_rn = "-"
            interarrival = 0

        else:
            arrival_rn = generator.generate()
            interarrival = get_interarrival_time(arrival_rn)
            arrival_time += interarrival

        service_rn = generator.generate()
        service_type = get_service_type(service_rn)

        # Display arrival random number
        if customer == 1:
            arrival_rn_display = "-"
        else:
            arrival_rn_display = f"{arrival_rn:.4f}"

        print(
            f"{customer:8} | "
            f"{arrival_rn_display:10} | "
            f"{interarrival:12} | "
            f"{arrival_time:12} | "
            f"{service_rn:.4f} | "
            f"{service_type}"
        )


# Run the program

generate_calendar_table()
