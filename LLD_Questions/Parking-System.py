from datetime import datetime
from enum import Enum


# --- Enum for Vehicle Size ---
class VehicleSize(Enum):
    MOTORCYCLE = 1
    COMPACT = 2
    LARGE = 3


# --- Base Vehicle Class ---
class Vehicle:
    def __init__(self, license_plate, size: VehicleSize):
        self.license_plate = license_plate
        self.size = size
        # Large vehicles (Bus) need 5 spots, others need 1
        self.spots_needed = 5 if size == VehicleSize.LARGE else 1

    def get_spots_needed(self):
        return self.spots_needed

    def get_size(self):
        return self.size

    def get_license_plate(self):
        return self.license_plate

    def can_fit_in_spot(self, spot) -> bool:
        """ Abstract method to be overridden """
        raise NotImplementedError("Subclasses must implement this!")


# --- Vehicle Types ---
class Bus(Vehicle):
    def __init__(self, license_plate):
        super().__init__(license_plate, VehicleSize.LARGE)

    def can_fit_in_spot(self, spot):
        return spot.spot_size == VehicleSize.LARGE


class Car(Vehicle):
    def __init__(self, license_plate):
        super().__init__(license_plate, VehicleSize.COMPACT)

    def can_fit_in_spot(self, spot):
        return spot.spot_size in (VehicleSize.COMPACT, VehicleSize.LARGE)


class Motorcycle(Vehicle):
    def __init__(self, license_plate):
        super().__init__(license_plate, VehicleSize.MOTORCYCLE)

    def can_fit_in_spot(self, spot):
        return True  # Motorcycles fit anywhere


# --- Parking Spot ---
class ParkingSpot:
    def __init__(self, level, row, spot_number, spot_size: VehicleSize):
        self.level = level
        self.row = row
        self.spot_number = spot_number
        self.spot_size = spot_size
        self.vehicle = None  # Initially empty

    def is_available(self):
        return self.vehicle is None

    def can_fit_vehicle(self, vehicle: Vehicle):
        return self.is_available() and vehicle.can_fit_in_spot(self)

    def park_vehicle(self, vehicle: Vehicle):
        if self.can_fit_vehicle(vehicle):
            self.vehicle = vehicle
            return True
        return False

    def remove_vehicle(self):
        self.vehicle = None

    def __repr__(self):
        return f"Spot({self.row}-{self.spot_number}, Size={self.spot_size.name}, Vehicle={self.vehicle.license_plate if self.vehicle else 'Empty'})"


# --- Parking Level ---
class Level:
    def __init__(self, level_number, num_spots):
        self.level_number = level_number
        self.spots = [
            ParkingSpot(self, row=i // 10, spot_number=i, spot_size=self.assign_size(i, num_spots))
            for i in range(num_spots)
        ]

    def assign_size(self, index, num_spots):
        """ Assigns spot size (e.g., first few Motorcycle, some Compact, rest Large) """
        if index < num_spots * 0.2:
            return VehicleSize.MOTORCYCLE
        elif index < num_spots * 0.7:
            return VehicleSize.COMPACT
        else:
            return VehicleSize.LARGE

    def park_vehicle(self, vehicle: Vehicle):
        for spot in self.spots:
            if spot.can_fit_vehicle(vehicle):
                return spot.park_vehicle(vehicle)
        return False

    def remove_vehicle(self, vehicle: Vehicle):
        for spot in self.spots:
            if spot.vehicle == vehicle:
                spot.remove_vehicle()
                return True
        return False


# --- Parking Lot ---
class ParkingLot:
    def __init__(self, num_levels, num_spots_per_level):
        self.levels = [Level(i, num_spots_per_level) for i in range(num_levels)]

    def park_vehicle(self, vehicle: Vehicle):
        for level in self.levels:
            if level.park_vehicle(vehicle):
                return True
        return False

    def remove_vehicle(self, vehicle: Vehicle):
        for level in self.levels:
            if level.remove_vehicle(vehicle):
                return True
        return False


# --- Ticket ---
class Ticket:
    def __init__(self, vehicle: Vehicle):
        self.vehicle = vehicle
        self.issue_time = datetime.now()
        self.exit_time = None

    def set_exit_time(self):
        self.exit_time = datetime.now()

    def get_duration_seconds(self):
        if not self.exit_time:
            return 0
        return (self.exit_time - self.issue_time).total_seconds()


# --- Payment Service ---
class PaymentService:
    def calculate_fee(self, ticket: Ticket):
        duration_hours = ticket.get_duration_seconds() / 3600
        return round(duration_hours * 1.0, 2)  # $1 per hour

    def process_payment(self, ticket: Ticket):
        fee = self.calculate_fee(ticket)
        print(f"Payment processed for ${fee}")


# --- Sample Run ---
if __name__ == "__main__":
    lot = ParkingLot(num_levels=2, num_spots_per_level=20)

    car = Car("CAR123")
    bike = Motorcycle("BIKE999")
    bus = Bus("BUS555")

    print("Parking Car:", lot.park_vehicle(car))
    print("Parking Motorcycle:", lot.park_vehicle(bike))
    print("Parking Bus:", lot.park_vehicle(bus))

    ticket = Ticket(car)
    import time; time.sleep(2)  # Simulate parking duration
    ticket.set_exit_time()

    pay = PaymentService()
    pay.process_payment(ticket)

    print("Removing Car:", lot.remove_vehicle(car))
