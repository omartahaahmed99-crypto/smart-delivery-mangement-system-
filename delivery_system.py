def check(condition, message):
    """Raise an error if a validation rule is broken."""
    if not condition:
        raise ValueError(message)


def num(x):
    """Print 3.0 as 3."""
    return f"{x:g}"


class Shipment:
    title = "Standard Shipment"

    def __init__(self, code, description, weight, fee, destination, address=""):
        check(description.strip(), "Description cannot be empty")
        check(destination.strip(), "Destination cannot be empty")
        check(weight > 0, "Weight must be greater than 0")
        check(fee > 0, "Delivery fee must be greater than 0")
        self.TrackingCode = code
        self.Description = description
        self.Weight = weight
        self.DeliveryFee = fee
        self.Destination = destination
        self.DeliveryAddress = address

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + self.Weight * 5

    def UpdateDeliveryFee(self, fee):
        check(fee > 0, "Delivery fee must be greater than 0")
        self.DeliveryFee = fee

    def extra_lines(self):
        return []  # child classes add their own lines here

    def PrintShipment(self):
        print(f"\n{self.title}\n")
        print(f"Tracking Code  : {self.TrackingCode}")
        print(f"Description    : {self.Description}")
        print(f"Weight         : {num(self.Weight)} KG")
        print(f"Delivery Fee   : {num(self.DeliveryFee)} EGP")
        for line in self.extra_lines():
            print(line)
        print(f"Estimated Cost : {num(self.EstimatedCost)} EGP")
        print("-" * 40)


class StandardShipment(Shipment):
    pass


class ExpressShipment(Shipment):
    title = "Express Shipment"

    def __init__(self, code, description, weight, fee, destination, address, extra_fee):
        super().__init__(code, description, weight, fee, destination, address)
        check(extra_fee >= 0, "Extra fee must be 0 or more")
        self.ExtraFee = extra_fee

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + self.Weight * 5 + self.ExtraFee

    def extra_lines(self):
        return [f"Extra Fee      : {num(self.ExtraFee)} EGP"]


class InternationalShipment(Shipment):
    title = "International Shipment"

    def __init__(self, code, description, weight, fee, destination, address, country, customs_fee):
        super().__init__(code, description, weight, fee, destination, address)
        check(country.strip(), "Destination country cannot be empty")
        check(customs_fee >= 0, "Customs fee must be 0 or more")
        self.DestinationCountry = country
        self.CustomsFee = customs_fee

    @property
    def EstimatedCost(self):
        return self.DeliveryFee + self.Weight * 5 + self.CustomsFee

    def extra_lines(self):
        return [f"Dest. Country  : {self.DestinationCountry}",
                f"Customs Fee    : {num(self.CustomsFee)} EGP"]


class DeliveryCenter:
    MAX = 20

    def __init__(self, name):
        self.CenterName = name
        self.__shipments = []  # private

    def __getitem__(self, key):
        """center[0] -> by position, center["SH001"] -> by tracking code."""
        if isinstance(key, int):
            return self.__shipments[key]
        for s in self.__shipments:
            if s.TrackingCode == key:
                return s
        return None

    def AddShipment(self, shipment):
        if len(self.__shipments) >= self.MAX:
            print("Center is full.")
            return False
        self.__shipments.append(shipment)
        print("Shipment Added Successfully.")
        return True

    def RemoveShipment(self, code):
        shipment = self[code]
        if shipment is None:
            return False
        self.__shipments.remove(shipment)
        return True

    def PrintAllShipments(self):
        print(f"\n{'=' * 40}\nDelivery Center : {self.CenterName}\n{'=' * 40}")
        for s in self.__shipments:
            s.PrintShipment()


def read_float(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Please enter a valid number.")


def read_shipment(kind):
    """Ask the user for the data and keep asking until it is valid."""
    print(f"\n--- {kind.title} ---")
    while True:
        try:
            base = [input("Tracking Code: "), input("Description: "),
                    read_float("Weight: "), read_float("Delivery Fee: "),
                    input("Destination: "), input("Delivery Address: ")]
            if kind is ExpressShipment:
                base.append(read_float("Extra Fee: "))
            elif kind is InternationalShipment:
                base += [input("Destination Country: "), read_float("Customs Fee: ")]
            return kind(*base)
        except ValueError as error:
            print("Invalid data:", error, "- please try again.")


def main():
    center = DeliveryCenter(input("Enter Delivery Center Name:\n"))

    for kind in (StandardShipment, ExpressShipment, InternationalShipment):
        center.AddShipment(read_shipment(kind))

    center.PrintAllShipments()

    found = center[input("\nEnter tracking code to search: ")]
    if found:
        print("Found:")
        found.PrintShipment()
    else:
        print("Shipment not found.")

    if center.RemoveShipment(input("\nEnter tracking code to remove: ")):
        print("Shipment removed.")
    else:
        print("Shipment not found.")

    center.PrintAllShipments()


main()
