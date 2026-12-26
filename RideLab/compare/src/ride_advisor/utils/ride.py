"""All prices are in INR. Comfort and Premium are exercise rates."""
RATES = {"economy": (50, 12), "comfort": (75, 15), "premium": (100, 20)}

def calculate_fare(distance, ride_type):
    base, rate = RATES[ride_type]
    return base + distance * rate

def get_traffic_multiplier(traffic):
    return {"low": 1.0, "medium": 1.2, "high": 1.5}[traffic]
