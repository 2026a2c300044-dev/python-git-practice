#import os

#print("Current Location: ", os.getcwd())
#print("Files Python can see here: ", os.listdir())


from utils.ride import calculate_fare, get_traffic_multiplier

def main():
    distance = float(input("Distance (km): "))
    traffic = input("Traffic (low/medium/high): ").strip().lower()
    ride = input("Ride (economy/comfort/premium): ").strip().lower()
    if ride not in ("economy", "comfort", "premium"):
        print("Invalid ride type")
        return
    if traffic not in ("low", "medium", "high"):
        print("Invalid traffic")
        return
    basic = calculate_fare(distance, ride)
    factor = get_traffic_multiplier(traffic)
    advice = {"high": "Heavy traffic expected. Consider starting early.",
              "medium": "Moderate traffic expected.",
              "low": "Traffic conditions look good."}
    print(f"Trip: {distance:g} km | {traffic} | {ride}")
    print(f"Basic fare: INR {basic:.2f}")
    print(f"Traffic factor: {factor:.1f}")
    print(f"Estimated fare: INR {basic * factor:.2f}")
    print(advice[traffic])

if __name__ == "__main__":
    main()
