
# ==========================================
# 1. DeliveryAddress Class
# ==========================================

class DeliveryAddress:

    def __init__(self, city, street, building_number):
        self.city = city
        self.street = street
        self.building_number = building_number

    def get_full_address(self):
        return f"{self.building_number}, {self.street}, {self.city}"


# ==========================================
# 2. Shipment Class (Base Class)
# ==========================================

class Shipment:

    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        self.__tracking_code = tracking_code
        self.__description = description
        self.__weight = weight
        self.__delivery_fee = delivery_fee
        self.__destination = destination

        # Validate values using setters
        self.description = description
        self.weight = weight
        self.delivery_fee = delivery_fee
        self.destination = destination

    # TrackingCode: Read Only
    @property
    def tracking_code(self):
        return self.__tracking_code

    # Description: Getter and Setter
    @property
    def description(self):
        return self.__description

    @description.setter
    def description(self, value):
        if isinstance(value, str) and value.strip():
            self.__description = value
        else:
            raise ValueError("Description cannot be empty!")

    # Weight: Getter and Setter
    @property
    def weight(self):
        return self.__weight

    @weight.setter
    def weight(self, value):
        if isinstance(value, (int, float)) and value > 0:
            self.__weight = value
        else:
            raise ValueError("Weight must be greater than 0!")

    # DeliveryFee: Getter and Setter
    @property
    def delivery_fee(self):
        return self.__delivery_fee

    @delivery_fee.setter
    def delivery_fee(self, value):
        if isinstance(value, (int, float)) and value > 0:
            self.__delivery_fee = value
        else:
            raise ValueError("Delivery Fee must be greater than 0!")

    # Destination: Getter and Setter
    @property
    def destination(self):
        return self.__destination

    @destination.setter
    def destination(self, value):
        if (isinstance(value, DeliveryAddress)
                and isinstance(value.city, str) and value.city.strip()
                and isinstance(value.street, str) and value.street.strip()):
            self.__destination = value
        else:
            raise ValueError("Destination cannot be empty!")

    # EstimatedCost Property
    @property
    def estimated_cost(self):
        return self.__delivery_fee + (self.__weight * 5)

    # UpdateDeliveryFee Method
    def update_delivery_fee(self, new_fee):
        self.delivery_fee = new_fee

    # PrintShipment Method
    def print_shipment(self):
        print("\n========== Shipment Information ==========")
        print("Shipment Type:", self.__class__.__name__)
        print("Tracking Code:", self.tracking_code)
        print("Description:", self.description)
        print("Weight:", self.weight)
        print("Delivery Fee:", self.delivery_fee)
        print("Destination:", self.destination.get_full_address())
        print("Estimated Cost:", self.estimated_cost)
        print("==========================================\n")


# ==========================================
# 3. StandardShipment Class
# ==========================================

class StandardShipment(Shipment):

    def __init__(self, tracking_code, description, weight, delivery_fee, destination):
        super().__init__(
            tracking_code,
            description,
            weight,
            delivery_fee,
            destination
        )


# ==========================================
# 4. ExpressShipment Class
# ==========================================

class ExpressShipment(Shipment):

    def __init__(self, tracking_code, description, weight,
                 delivery_fee, destination, extra_fee):

        super().__init__(
            tracking_code,
            description,
            weight,
            delivery_fee,
            destination
        )

        self.extra_fee = extra_fee

    # ExtraFee: Getter and Setter
    @property
    def extra_fee(self):
        return self.__extra_fee

    @extra_fee.setter
    def extra_fee(self, value):
        if isinstance(value, (int, float)) and value >= 0:
            self.__extra_fee = value
        else:
            raise ValueError("Extra Fee must be greater than or equal to 0!")

    # Override EstimatedCost
    @property
    def estimated_cost(self):
        return super().estimated_cost + self.extra_fee

    # Override PrintShipment
    def print_shipment(self):
        super().print_shipment()
        print("Extra Fee:", self.extra_fee)
        print("Total Express Cost:", self.estimated_cost)


# ==========================================
# 5. InternationalShipment Class
# ==========================================

class InternationalShipment(Shipment):

    def __init__(self, tracking_code, description, weight,
                 delivery_fee, destination, destination_country, customs_fee):

        super().__init__(
            tracking_code,
            description,
            weight,
            delivery_fee,
            destination
        )

        self.destination_country = destination_country
        self.customs_fee = customs_fee

    # DestinationCountry: Getter and Setter
    @property
    def destination_country(self):
        return self.__destination_country

    @destination_country.setter
    def destination_country(self, value):
        if isinstance(value, str) and value.strip():
            self.__destination_country = value
        else:
            raise ValueError("Destination Country cannot be empty!")

    # CustomsFee: Getter and Setter
    @property
    def customs_fee(self):
        return self.__customs_fee

    @customs_fee.setter
    def customs_fee(self, value):
        if isinstance(value, (int, float)) and value >= 0:
            self.__customs_fee = value
        else:
            raise ValueError("Customs Fee must be greater than or equal to 0!")

    # Override EstimatedCost
    @property
    def estimated_cost(self):
        return super().estimated_cost + self.customs_fee

    # Override PrintShipment
    def print_shipment(self):
        super().print_shipment()
        print("Destination Country:", self.destination_country)
        print("Customs Fee:", self.customs_fee)
        print("Total International Cost:", self.estimated_cost)


# ==========================================
# 6. DeliveryCenter Class
# ==========================================

class DeliveryCenter:

    def __init__(self, center_name):
        self.__center_name = center_name
        self.__shipments = [None] * 20

    # CenterName: Getter and Setter
    @property
    def center_name(self):
        return self.__center_name

    @center_name.setter
    def center_name(self, value):
        if isinstance(value, str) and value.strip():
            self.__center_name = value
        else:
            raise ValueError("Center Name cannot be empty!")

    # Indexer: Get Shipment
    def __getitem__(self, index):
        if isinstance(index, int) and 0 <= index < 20:
            return self.__shipments[index]
        return None

    # Indexer: Set Shipment
    def __setitem__(self, index, shipment):
        if isinstance(index, int) and 0 <= index < 20:
            if shipment is None or isinstance(shipment, Shipment):
                self.__shipments[index] = shipment

    # AddShipment Method
    def add_shipment(self, shipment):

        if not isinstance(shipment, Shipment):
            return False

        for i in range(20):
            if self.__shipments[i] is None:
                self.__shipments[i] = shipment
                return True

        return False

    # RemoveShipment Method
    def remove_shipment(self, tracking_code):

        for i in range(20):
            shipment = self.__shipments[i]

            if shipment is not None:
                if shipment.tracking_code == tracking_code:
                    self.__shipments[i] = None
                    return True

        return False

    # PrintAllShipments Method
    def print_all_shipments(self):

        print("\n==========================================")
        print("Delivery Center:", self.center_name)
        print("========== All Shipments ==========")

        found = False

        for i in range(20):
            shipment = self.__shipments[i]

            if shipment is not None:
                shipment.print_shipment()
                found = True

        if not found:
            print("No shipments available.")

        print("==========================================")


# ==========================================
# 7. Input Helper Functions
# ==========================================

def read_non_empty(prompt):

    while True:
        value = input(prompt)

        if value.strip():
            return value

        print("Input cannot be empty! Try again.")


def read_positive_number(prompt):

    while True:
        try:
            value = float(input(prompt))

            if value > 0:
                return value

            print("Value must be greater than 0!")

        except ValueError:
            print("Please enter a valid number!")


def read_non_negative_number(prompt):

    while True:
        try:
            value = float(input(prompt))

            if value >= 0:
                return value

            print("Value must be greater than or equal to 0!")

        except ValueError:
            print("Please enter a valid number!")


# ==========================================
# 8. Main Program
# ==========================================

def main():

    print("==========================================")
    print("     SMART DELIVERY MANAGEMENT SYSTEM")
    print("==========================================")

    # Create Delivery Center
    center_name = read_non_empty("Enter Delivery Center Name: ")

    center = DeliveryCenter(center_name)

    print("\nDelivery Center Created Successfully!")

    # --------------------------------------
    # Create Standard Shipment
    # --------------------------------------

    print("\n========== Standard Shipment ==========")

    tracking_code = input("Enter Tracking Code: ")
    description = read_non_empty("Enter Description: ")
    weight = read_positive_number("Enter Weight: ")
    delivery_fee = read_positive_number("Enter Delivery Fee: ")

    print("\nEnter Destination Address:")

    city = read_non_empty("Enter City: ")
    street = read_non_empty("Enter Street: ")
    building_number = int(input("Enter Building Number: "))

    destination = DeliveryAddress(city, street, building_number)

    standard = StandardShipment(
        tracking_code,
        description,
        weight,
        delivery_fee,
        destination
    )

    if center.add_shipment(standard):
        print("Standard Shipment Added Successfully!")

    # --------------------------------------
    # Create Express Shipment
    # --------------------------------------

    print("\n========== Express Shipment ==========")

    tracking_code = input("Enter Tracking Code: ")
    description = read_non_empty("Enter Description: ")
    weight = read_positive_number("Enter Weight: ")
    delivery_fee = read_positive_number("Enter Delivery Fee: ")

    print("\nEnter Destination Address:")

    city = read_non_empty("Enter City: ")
    street = read_non_empty("Enter Street: ")
    building_number = int(input("Enter Building Number: "))

    destination = DeliveryAddress(city, street, building_number)

    extra_fee = read_non_negative_number("Enter Extra Fee: ")

    express = ExpressShipment(
        tracking_code,
        description,
        weight,
        delivery_fee,
        destination,
        extra_fee
    )

    if center.add_shipment(express):
        print("Express Shipment Added Successfully!")

    # --------------------------------------
    # Create International Shipment
    # --------------------------------------

    print("\n========== International Shipment ==========")

    tracking_code = input("Enter Tracking Code: ")
    description = read_non_empty("Enter Description: ")
    weight = read_positive_number("Enter Weight: ")
    delivery_fee = read_positive_number("Enter Delivery Fee: ")

    print("\nEnter Destination Address:")

    city = read_non_empty("Enter City: ")
    street = read_non_empty("Enter Street: ")
    building_number = int(input("Enter Building Number: "))

    destination = DeliveryAddress(city, street, building_number)

    destination_country = read_non_empty("Enter Destination Country: ")
    customs_fee = read_non_negative_number("Enter Customs Fee: ")

    international = InternationalShipment(
        tracking_code,
        description,
        weight,
        delivery_fee,
        destination,
        destination_country,
        customs_fee
    )

    if center.add_shipment(international):
        print("International Shipment Added Successfully!")

    # --------------------------------------
    # Print All Shipments
    # --------------------------------------

    center.print_all_shipments()

    # --------------------------------------
    # Search Shipment
    # --------------------------------------

    print("\n========== Search Shipment ==========")

    search_code = input("Enter Tracking Code to Search: ")

    found = False

    for i in range(20):

        shipment = center[i]

        if shipment is not None:
            if shipment.tracking_code == search_code:
                print("\nShipment Found!")
                shipment.print_shipment()
                found = True
                break

    if not found:
        print("Shipment not found.")

    # --------------------------------------
    # Remove Shipment
    # --------------------------------------

    print("\n========== Remove Shipment ==========")

    remove_code = input("Enter Tracking Code to Remove: ")

    if center.remove_shipment(remove_code):
        print("Shipment Removed Successfully!")
    else:
        print("Shipment not found. Cannot Remove.")

    # --------------------------------------
    # Print Remaining Shipments
    # --------------------------------------

    print("\n========== Remaining Shipments ==========")

    center.print_all_shipments()


# ==========================================
# Program Entry Point
# ==========================================

if __name__ == "__main__":
    main()
