class Car:
    def __init__(self, car_id, brand, model, car_type, price_per_day):
        self.car_id = car_id
        self.brand = brand
        self.model = model
        self.car_type = car_type
        self.price_per_day = price_per_day
        self.available = True

    def display_info(self):
        status = "Available" if self.available else "Rented"
        print(
            f"{self.car_id}: {self.brand} {self.model} | "
            f"{self.car_type} | €{self.price_per_day}/day | {status}"
        )


class Customer:
    def __init__(self, customer_id, name, email):
        self.customer_id = customer_id
        self.name = name
        self.email = email

    def display_info(self):
        print(f"Customer: {self.name}, Email: {self.email}")


class Rental:
    def __init__(self, rental_id, car, customer, days):
        self.rental_id = rental_id
        self.car = car
        self.customer = customer
        self.days = days
        self.total_cost = 0

    def calculate_cost(self):
        self.total_cost = self.car.price_per_day * self.days
        return self.total_cost

    def rent_car(self):
        if self.car.available:
            if self.days <= 0:
                print("Rental duration must be positive.")
                return False

            self.car.available = False
            self.calculate_cost()

            print("\nRental successful!")
            self.display_rental()
            return True

        print("Sorry, this car is not available.")
        return False

    def return_car(self):
        if not self.car.available:
            self.car.available = True
            print(f"{self.car.brand} {self.car.model} returned successfully!")
            return True

        print("This car has not been rented.")
        return False

    def display_rental(self):
        print("\n--- RENTAL DETAILS ---")
        print(f"Rental ID: {self.rental_id}")
        print(f"Customer: {self.customer.name}")
        print(f"Car: {self.car.brand} {self.car.model}")
        print(f"Duration: {self.days} days")
        print(f"Total cost: €{self.total_cost:.2f}")


class CarRentalService:
    def __init__(self):
        self.cars = [
            Car(1, "Toyota", "Yaris", "Economy", 30),
            Car(2, "Volkswagen", "Passat", "Sedan", 45),
            Car(3, "BMW", "X5", "SUV", 65),
            Car(4, "Mercedes", "S-Class", "Luxury", 100)
        ]
        self.rentals = []

    def display_cars(self):
        print("\n--- AVAILABLE CARS ---")
        for car in self.cars:
            car.display_info()

    def create_rental(self, customer, car_id, days):
        car = next(
            (c for c in self.cars if c.car_id == car_id),
            None
        )

        if car is None:
            print("Car not found.")
            return

        rental = Rental(
            len(self.rentals) + 1,
            car,
            customer,
            days
        )

        if rental.rent_car():
            self.rentals.append(rental)

    def return_rental(self, rental_id):
        rental = next(
            (r for r in self.rentals if r.rental_id == rental_id),
            None
        )

        if rental:
            rental.return_car()
        else:
            print("Rental not found.")

    def display_rentals(self):
        print("\n--- RENTAL HISTORY ---")
        for rental in self.rentals:
            rental.display_rental()


def main():
    service = CarRentalService()

    customer = Customer(
        1,
        "John Smith",
        "john@example.com"
    )

    while True:
        print("\n===== CAR RENTAL SERVICE =====")
        print("1. Display cars")
        print("2. Rent a car")
        print("3. Return a car")
        print("4. Display rental history")
        print("5. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            service.display_cars()

        elif choice == "2":
            service.display_cars()

            try:
                car_id = int(input("Enter car ID: "))
                days = int(input("Enter rental duration (days): "))
                service.create_rental(customer, car_id, days)
            except ValueError:
                print("Please enter valid numbers.")

        elif choice == "3":
            try:
                rental_id = int(input("Enter rental ID: "))
                service.return_rental(rental_id)
            except ValueError:
                print("Please enter a valid rental ID.")

        elif choice == "4":
            service.display_rentals()

        elif choice == "5":
            print("Thank you for using our service!")
            break

        else:
            print("Invalid option. Try again.")


if __name__ == "__main__":
    main()