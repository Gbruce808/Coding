from car_class import Car
import car_objects
import race

def main():
    
    race.display_car_tup()
    car_choice1 = race.sel_car1()
    Car.show_specs(car_choice1)

    race.display_car_tup()
    car_choice2 = race.sel_car2()
    Car.show_specs(car_choice2)
    
    race.show_car1_vs_car2(car_choice1, car_choice2)

    race.compare_cars(car_choice1, car_choice2)

main()