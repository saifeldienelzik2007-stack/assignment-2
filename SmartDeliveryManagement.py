# Smart Delivery Management System - OOP Assignment 02

class Shipment:
    def __init__(self, tracking_code, description, weight, delivery_fee, destination, delivery_address):
        self.tracking_code = tracking_code
        self.description = description
        self.weight = weight
        self.delivery_fee = delivery_fee
        self.destination = destination
        self.delivery_address = delivery_address

    @property
    def tracking_code(self):
        return self._tracking_code

    @tracking_code.setter
    def tracking_code(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Tracking code cannot be empty.")
        self._tracking_code = value.strip()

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
            raise ValueError("Weight must be greater than 0.")
        self._weight = value

    @property
    def delivery_fee(self):
        return self._delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        value = float(value)
        if value <= 0:
            raise ValueError("Delivery fee must be greater than 0.")
        self._delivery_fee = value

    @property
    def destination(self):
        return self._destination

    @destination.setter
    def destination(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Destination cannot be empty.")
        self._destination = value.strip()

    @property
    def delivery_address(self):
        return self._delivery_address

    @delivery_address.setter
    def delivery_address(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Delivery address cannot be empty.")
        self._delivery_address = value.strip()

    @property
    def estimated_cost(self):
        return self.delivery_fee + (self.weight * 5)

    def update_delivery_fee(self, new_fee):
        self.delivery_fee = new_fee

    def print_shipment(self):
        print(f"Tracking Code    : {self.tracking_code}")
        print(f"Description      : {self.description}")
        print(f"Weight           : {self.weight:g} KG")
        print(f"Delivery Fee     : {self.delivery_fee:g} EGP")
        print(f"Destination      : {self.destination}")
        print(f"Delivery Address : {self.delivery_address}")
        print(f"Estimated Cost   : {self.estimated_cost:g} EGP")


class StandardShipment(Shipment):
    def print_shipment(self):
        print("\nStandard Shipment")
        super().print_shipment()


class ExpressShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address, extra_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)
        self.extra_fee = extra_fee

    @property
    def extra_fee(self):
        return self._extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Extra fee cannot be negative.")
        self._extra_fee = value

    @property
    def estimated_cost(self):
        return super().estimated_cost + self.extra_fee

    def print_shipment(self):
        print("\nExpress Shipment")
        print(f"Tracking Code    : {self.tracking_code}")
        print(f"Description      : {self.description}")
        print(f"Weight           : {self.weight:g} KG")
        print(f"Delivery Fee     : {self.delivery_fee:g} EGP")
        print(f"Destination      : {self.destination}")
        print(f"Delivery Address : {self.delivery_address}")
        print(f"Extra Fee        : {self.extra_fee:g} EGP")
        print(f"Estimated Cost   : {self.estimated_cost:g} EGP")


class InternationalShipment(Shipment):
    def __init__(self, tracking_code, description, weight, delivery_fee,
                 destination, delivery_address, destination_country, customs_fee):
        super().__init__(tracking_code, description, weight, delivery_fee,
                         destination, delivery_address)
        self.destination_country = destination_country
        self.customs_fee = customs_fee

    @property
    def destination_country(self):
        return self._destination_country

    @destination_country.setter
    def destination_country(self, value):
        if not isinstance(value, str) or not value.strip():
            raise ValueError("Destination country cannot be empty.")
        self._destination_country = value.strip()

    @property
    def customs_fee(self):
        return self._customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        value = float(value)
        if value < 0:
            raise ValueError("Customs fee cannot be negative.")
        self._customs_fee = value

    @property
    def estimated_cost(self):
        return super().estimated_cost + self.customs_fee

    def print_shipment(self):
        print("\nInternational Shipment")
        print(f"Tracking Code      : {self.tracking_code}")
        print(f"Description        : {self.description}")
        print(f"Weight             : {self.weight:g} KG")
        print(f"Delivery Fee       : {self.delivery_fee:g} EGP")
        print(f"Destination        : {self.destination}")
        print(f"Delivery Address   : {self.delivery_address}")
        print(f"Destination Country: {self.destination_country}")
        print(f"Customs Fee        : {self.customs_fee:g} EGP")
        print(f"Estimated Cost     : {self.estimated_cost:g} EGP")


class DeliveryCenter:
    MAX_SHIPMENTS = 20

    def __init__(self, center_name):
        if not isinstance(center_name, str) or not center_name.strip():
            raise ValueError("Center name cannot be empty.")
        self.center_name = center_name.strip()
        self.__shipments = []

    @property
    def shipments(self):
        return self.__shipments.copy()

    def __getitem__(self, key):
        if isinstance(key, int):
            return self.__shipments[key]
        if isinstance(key, str):
            for shipment in self.__shipments:
                if shipment.tracking_code.lower() == key.lower():
                    return shipment
            return None
        raise TypeError("Use an integer index or a tracking code.")

    def add_shipment(self, shipment):
        if shipment is None or len(self.__shipments) >= self.MAX_SHIPMENTS:
            return False
        if self[shipment.tracking_code] is not None:
            return False
        self.__shipments.append(shipment)
        return True

    def remove_shipment(self, tracking_code):
        for index, shipment in enumerate(self.__shipments):
            if shipment.tracking_code.lower() == tracking_code.lower():
                self.__shipments.pop(index)
                return True
        return False

    def print_all_shipments(self):
        print("\n" + "=" * 48)
        print(f"Delivery Center: {self.center_name}")
        print("=" * 48)
        if not self.__shipments:
            print("There are no shipments in this center.")
            return
        for shipment in self.__shipments:
            shipment.print_shipment()
            print("-" * 48)


def read_text(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("This field cannot be empty. Try again.")


def read_number(message, allow_zero=False):
    while True:
        try:
            value = float(input(message))
            if value > 0 or (allow_zero and value >= 0):
                return value
            print("Enter a valid number.")
        except ValueError:
            print("Please enter a number.")


def read_common_shipment_data():
    return {
        "tracking_code": read_text("Tracking Code: "),
        "description": read_text("Description: "),
        "weight": read_number("Weight (KG): "),
        "delivery_fee": read_number("Delivery Fee (EGP): "),
        "destination": read_text("Destination: "),
        "delivery_address": read_text("Delivery Address: "),
    }


def main():
    print("Smart Delivery Management System")
    print("--------------------------------")
    center = DeliveryCenter(read_text("Enter Delivery Center Name: "))

    print("\nEnter Standard Shipment data:")
    standard = StandardShipment(**read_common_shipment_data())

    print("\nEnter Express Shipment data:")
    express_data = read_common_shipment_data()
    express = ExpressShipment(
        **express_data,
        extra_fee=read_number("Extra Fee (EGP): ", allow_zero=True)
    )

    print("\nEnter International Shipment data:")
    international_data = read_common_shipment_data()
    international = InternationalShipment(
        **international_data,
        destination_country=read_text("Destination Country: "),
        customs_fee=read_number("Customs Fee (EGP): ", allow_zero=True)
    )

    for shipment in (standard, express, international):
        if center.add_shipment(shipment):
            print("Shipment added successfully.")
        else:
            print(f"Could not add shipment {shipment.tracking_code}.")

    center.print_all_shipments()

    search_code = read_text("\nEnter a tracking code to search for: ")
    found = center[search_code]
    if found:
        print("\nShipment found:")
        found.print_shipment()
    else:
        print("Shipment was not found.")

    remove_code = read_text("\nEnter a tracking code to remove: ")
    if center.remove_shipment(remove_code):
        print("Shipment removed successfully.")
    else:
        print("Shipment was not found, so nothing was removed.")

    center.print_all_shipments()


if __name__ == "__main__":
    main()
