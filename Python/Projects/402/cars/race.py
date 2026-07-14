from car_class import Car
import car_objects as co

# Tuple of all car objects
car_tup = (
    co.corolla_rxi,
    co.sentra_gxi,
    co.ballade_vtec,
    co.golf_gti,
    co.astra_gsi,
    co.laser_160i,
    co.mazda_astina,
    co.golf_vr6,
    co.civic_vti,
    co.conquest_rsi,
    co.bmw_318is
)

# --- Display available cars ---

def display_car_tup():
    print("\n=== Welcome to the GQ street racing ===\n")
    print("<<< Available Cars >>>\n")
    for index, car in enumerate(car_tup, start = 1):
        print(f"{index}: {car.make} {car.model}")
    print()
    

# Select Car 1
def sel_car1():
    while True:
        try:
            car1 = int(input("Choose first car (1 - 11): "))
            if car1 >= 1 and car1 <= 11:
                car_choice1 = car_tup[car1 - 1]
                print(f"You have selected: {car_choice1.make} {car_choice1.model}")
                return car_choice1 
            else:
                print("Invalid selection please choose between cars 1 to 11.")
        except ValueError:
            print("Invalid input.")


def sel_car2():
    while True:
        try: 
            car2 = int(input("choose second car (1-11): "))
            if car2 >= 1 and car2 <= 11:
                car_choice2 = car_tup[car2 - 1]
                print(f"You have selected: {car_choice2.make} {car_choice2.model}")
                return car_choice2 
            else:
                print("Invalid selection please choose between cars 1 to 11.")
        except ValueError:
            print("Invalid input.")


def show_car1_vs_car2(car_choice1, car_choice2):
    ch1_str = f"\n{car_choice1.make} {car_choice1.model}"
    ch2_str = f"{car_choice2.make} {car_choice2.model}"
    print(f"{ch1_str} vs {ch2_str}")

def compare_cars(car1, car2):
    """
    Compares two Car objects on power-to-weight, top speed, and 0-100 km/h.
    Prints stats and declares a winner for each category and overall.
    """

    # Calculate power-to-weight
    pw1 = car1.power_to_weight()
    pw2 = car2.power_to_weight()

    print(f"\n=== Race Stats ===")
    print(f"{car1.make} {car1.model}:")
    print(f"  Power-to-weight: {pw1:.3f} kW/kg")
    print(f"  Top speed: {car1.top_speed_kmh} km/h")
    print(f"  0-100 km/h: {car1.zero_to_100_s:.2f} s\n")

    print(f"{car2.make} {car2.model}:")
    print(f"  Power-to-weight: {pw2:.3f} kW/kg")
    print(f"  Top speed: {car2.top_speed_kmh} km/h")
    print(f"  0-100 km/h: {car2.zero_to_100_s:.2f} s\n")

    # Compare categories
    print("=== Category Winners ===")
    pw_winner = car1.make + " " + car1.model if pw1 > pw2 else car2.make + " " + car2.model
    print(f"Power-to-weight winner: {pw_winner}")

    top_speed_winner = car1.make + " " + car1.model if car1.top_speed_kmh > car2.top_speed_kmh else car2.make + " " + car2.model
    print(f"Top speed winner: {top_speed_winner}")

    zero_to_100_winner = car1.make + " " + car1.model if car1.zero_to_100_s < car2.zero_to_100_s else car2.make + " " + car2.model
    print(f"0-100 km/h winner: {zero_to_100_winner}")

    # Overall winner: count wins
    car1_score = 0
    car2_score = 0

    if pw1 > pw2:
        car1_score += 1
    else:
        car2_score += 1

    if car1.top_speed_kmh > car2.top_speed_kmh:
        car1_score += 1
    else:
        car2_score += 1

    if car1.zero_to_100_s < car2.zero_to_100_s:
        car1_score += 1
    else:
        car2_score += 1

    overall_winner = car1.make + " " + car1.model if car1_score > car2_score else car2.make + " " + car2.model
    print(f"\n=== Overall Winner: {overall_winner} ===\n")
