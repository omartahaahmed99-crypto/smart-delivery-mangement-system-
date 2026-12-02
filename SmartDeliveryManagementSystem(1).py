from copy import copy


class DeliveryAddress:
    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number}, {self.street}, {self.city}"

    def __str__(self):
        return self.get_full_address()


class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self._tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self._delivery_fee = 0
        self.update_delivery_fee(delivery_fee)
        self.destination = destination

    @property
    def tracking_code(self):
        # Read-only property
        return self._tracking_code

    @property
    def description(self):
        return self._description

    @description.setter
    def description(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Description cannot be empty.")
        self._description = value.strip()

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Weight must be greater than zero.")
        self._weight = value

    @property
    def delivery_fee(self):
        # Public getter; change it through update_delivery_fee()
        return self._delivery_fee

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        new_fee = float(new_fee)
        if new_fee > 0:
            self._delivery_fee = new_fee
            return True
        return False

    def print_shipment(self):
        print("\n--- Shipment Information ---")
        print(f"Tracking Code : {self.tracking_code}")
        print(f"Description   : {self.description}")
        print(f"Weight        : {self.weight:.2f}")
        print(f"Delivery Fee  : {self.delivery_fee:.2f}")
        print(f"Destination   : {self.destination.get_full_address()}")
        print(f"Estimated Cost: {self.estimated_cost:.2f}")


class DeliveryCenter:
    CAPACITY = 10

    def __init__(self):
        self._shipments = [None] * self.CAPACITY

    def __getitem__(self, index):
        if not isinstance(index, int) or index < 0 or index >= self.CAPACITY:
            return None
        return self._shipments[index]

    def __setitem__(self, index, shipment):
        if isinstance(index, int) and 0 <= index < self.CAPACITY:
            self._shipments[index] = shipment

    def add_shipment(self, shipment):
        for index in range(self.CAPACITY):
            if self._shipments[index] is None:
                self._shipments[index] = shipment
                return True
        return False

    def find_shipment(self, tracking_code):
        for shipment in self._shipments:
            if shipment is not None and shipment.tracking_code == tracking_code:
                return shipment
        return None


def read_shipment(number):
    print(f"\nEnter details for shipment {number}:")
    tracking_code = input("Tracking code: ").strip()
    description = input("Description: ").strip()

    while True:
        try:
            weight = float(input("Weight: "))
            if weight <= 0:
                print("Weight must be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:
            delivery_fee = float(input("Delivery fee: "))
            if delivery_fee <= 0:
                print("Delivery fee must be greater than zero.")
                continue
            break
        except ValueError:
            print("Please enter a valid number.")

    city = input("Destination city: ").strip()
    street = input("Destination street: ").strip()

    while True:
        try:
            building_number = int(input("Building number: "))
            break
        except ValueError:
            print("Please enter a whole number.")

    destination = DeliveryAddress(city, street, building_number)
    return Shipment(tracking_code, description, weight, delivery_fee, destination)


def main():
    center = DeliveryCenter()

    # Read and add three shipments
    for number in range(1, 4):
        shipment = read_shipment(number)
        if center.add_shipment(shipment):
            print("Shipment added successfully.")
        else:
            print("Delivery center is full.")

    # Print the three shipments using the indexer (__getitem__)
    print("\n========== ALL SHIPMENTS ==========")
    for index in range(3):
        shipment = center[index]
        if shipment is not None:
            shipment.print_shipment()

    # Search by tracking code
    code = input("\nEnter tracking code to search: ").strip()
    found_shipment = center.find_shipment(code)

    if found_shipment is not None:
        found_shipment.print_shipment()
    else:
        print("Shipment not found")

    # Demonstrate copying a DeliveryAddress object
    print("\n========== ADDRESS COPY DEMONSTRATION ==========")
    first_address = DeliveryAddress("Cairo", "Tahrir Street", 10)
    second_address = copy(first_address)
    second_address.city = "Giza"

    print("First address :", first_address.get_full_address())
    print("Copied address:", second_address.get_full_address())


if __name__ == "__main__":
    main()
