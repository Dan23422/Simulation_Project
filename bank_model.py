# Random Number Generator (LCG)
class RandomGenerator:

    def __init__(self, seed=42):
        self.z = seed
        self.a = 1664525
        self.c = 1013904223
        self.m = 2 ** 32

    def generate(self):
        self.z = (self.a * self.z + self.c) % self.m
        return self.z / self.m


# Convert random number to interarrival time
def get_interarrival_time(rn):

    if rn < 0.15:
        return 0
    elif rn < 0.40:
        return 1
    elif rn < 0.65:
        return 2
    else:
        return 3


# Determine the type of service
def get_service_type(rn):

    if rn < 0.30:
        return "Account Service"
    else:
        return "Deposit/Withdraw"


# Generate teller service time
def get_teller_service_time(rn):

    if rn < 0.20:
        return 2
    elif rn < 0.50:
        return 3
    else:
        return 4


# Generate account service time
def get_account_service_time(rn):

    if rn < 0.20:
        return 4
    elif rn < 0.70:
        return 6
    else:
        return 8


# Generate all customer data
def generate_customers(number, generator):

    customers = []
    arrival_time = 0

    for i in range(number):

        # First customer arrives at time zero
        if i == 0:
            arrival_rn = None
            interarrival = 0

        else:
            # Generate random number for interarrival time
            arrival_rn = generator.generate()
            interarrival = get_interarrival_time(arrival_rn)

            arrival_time += interarrival

        # Generate random number for service type
        service_rn = generator.generate()
        service_type = get_service_type(service_rn)

        # Generate random number for service time
        service_time_rn = generator.generate()

        # Determine service time according to service type
        if service_type == "Account Service":
            service_time = get_account_service_time(service_time_rn)
        else:
            service_time = get_teller_service_time(service_time_rn)

        # Store customer information
        customer = {
            "id": i + 1,
            "arrival_rn": arrival_rn,
            "interarrival": interarrival,
            "arrival_time": arrival_time,
            "service_rn": service_rn,
            "service_type": service_type,
            "service_time_rn": service_time_rn,
            "service_time": service_time
        }

        customers.append(customer)

    return customers


# Choose the correct queue
def choose_queue(service_type, drive_in_waiting):

    if service_type == "Account Service":
        return "Customer Service"

    elif drive_in_waiting < 2:
        return "Drive-in Teller"

    else:
        return "Inside Teller"