from abc import ABC, abstractmethod
import datetime
import math

class VehicleType:
    Motorcycle = 'S'
    Car = 'M'
    Truck = 'L'

class BaseVehicle(ABC):
    def __init__(self, reg_number, hourly_rate):
        self.reg_number = reg_number
        self.hourly_rate = hourly_rate
        
    # def get_reg_number(self):
    #     return self.reg_number
    
    @abstractmethod    
    def get_size(self):
        pass
        
    # def get_hourly_rate(self):
    #     return self.hourly_rate
    
        
class Motorcycle(BaseVehicle):
    def __init__(self, reg_number):
        super().__init__(reg_number, hourly_rate=1.00)
        
    def get_size(self):
        return VehicleType.Motorcycle

class Car(BaseVehicle):
    def __init__(self, reg_number):
        super().__init__(reg_number, hourly_rate=2.00)
        
    def get_size(self):
        return VehicleType.Car
        
class Truck(BaseVehicle):
    def __init__(self, reg_number):
        super().__init__(reg_number, hourly_rate=3.00)
        
    def get_size(self):
        return VehicleType.Truck
    

class Ticket:
    def __init__(self, ticket_id, vehicle_reg_num, spot_id, entry_time, hourly_rate):
        self.ticket_id = ticket_id
        self.vehicle_reg_num = vehicle_reg_num
        self.spot_id = spot_id
        self.entry_time = entry_time
        self.hourly_rate = hourly_rate
        
    def get_duration(self, exit_time):
        return exit_time - self.entry_time
        
class Spot:
    def __init__(self, spot_id, size):
        self.spot_id = spot_id
        self.size = size
        self.is_occupied = False
        self.parked_vehicle_reg = None
        
    def park(self, reg_number):
        self.is_occupied = True
        self.parked_vehicle_reg = reg_number
        
    def unpark(self):
        self.is_occupied = False
        self.parked_vehicle_reg = None
        
class SpotSize:
    S = 'S'
    M = 'M'
    L = 'L'
    
class ParkingSpace:
    def __init__(self, num_s, num_m, num_l):
        self.available_slots = {SpotSize.S: [], SpotSize.M: [], SpotSize.L: []}
        self.occupied_space = {}
        self._initialize_spots(num_s, num_m, num_l)
        
    def _initialize_spots(self, num_s, num_m, num_l):
        spot_id_counter = 1
        
        for i in range(num_s):
            spot = Spot(f"S-{spot_id_counter}", SpotSize.S)
            self.available_slots[SpotSize.S].append(spot)
            spot_id_counter += 1
            
        for i in range(num_m):
            spot = Spot(f"M-{spot_id_counter}", SpotSize.M)
            self.available_slots[SpotSize.M].append(spot)
            spot_id_counter += 1
            
        for i in range(num_l):
            spot = Spot(f"L-{spot_id_counter}", SpotSize.L)
            self.available_slots[SpotSize.L].append(spot)
            spot_id_counter += 1
        
    SPOT_PREFERENCE = {
        VehicleType.Motorcycle: [SpotSize.S, SpotSize.M, SpotSize.L],
        VehicleType.Car:[SpotSize.M, SpotSize.L],
        VehicleType.Truck: [SpotSize.L]
    }
        
        
    def find_and_park(self, vehicle_size, reg_number):
        possible_sizes = self.SPOT_PREFERENCE.get(vehicle_size, [])
        
        for size in possible_sizes:
            if self.available_slots[size]:
                spot = self.available_slots[size].pop(0)
                spot.park(reg_number)\
                
                self.occupied_space[spot.spot_id] = spot
                return spot.spot_id
        
        return None
        
    def unpark_vehicle(self, spot_id):
        if spot_id in self.occupied_space:
            spot = self.occupied_space.pop(spot_id)
            spot.unpark()
            self.available_slots[spot.size].append(spot)
            return True
        return False
    

class ParkingSystem:
    def __init__(self, num_s, num_m, num_l):
        self.parking_space = ParkingSpace(num_s, num_m, num_l)
        self.active_tickets = {}
        self.next_ticket_id = 1
        
    def park_vehicle(self, vehicle: BaseVehicle):
        spot_id = self.parking_space.find_and_park(vehicle.get_size(), vehicle.reg_number)
        
        if spot_id:
            ticket = Ticket(
                self.next_ticket_id,
                vehicle.reg_number,
                spot_id,
                datetime.datetime.now(),
                vehicle.hourly_rate)
            self.active_tickets[vehicle.reg_number] = ticket
            self.next_ticket_id += 1
            print(f"Ticket {ticket.ticket_id} issued for {vehicle.reg_number} at spot {spot_id}.")
            return ticket
        else:
            print(f"No available spot for vehicle {vehicle.reg_number}.")
            return None
            
    def unpark_vehicle(self, reg_number):
        # 1. Retrieve Ticket
        if reg_number not in self.active_tickets:
            print(f"No active ticket found for vehicle {reg_number}.")
            return
            
        ticket = self.active_tickets.pop(reg_number)
        exit_time = datetime.datetime.now()
        
        # 2. Calculate Fee (delegates)
        # Assuming ParkingFeeCalculator is a class/function
        fee_calculator = ParkingFeeCalculator()
        fee = fee_calculator.calculate(ticket, exit_time)
        
        # 3. Free Spot (delegates to ParkingSpace)
        self.parking_space.unpark_vehicle(ticket.spot_id)
        
        print(f"Vehicle {reg_number} exited. Total Fee: ${fee:.2f}")
 
 
class ParkingFeeCalculator:
    def calculate(self, ticket, exit_time):
        duration = exit_time - ticket.entry_time
        duration_hours = math.ceil(duration.total_seconds()/3600)
        
        total_fee = duration_hours * ticket.hourly_rate
        return total_fee

if __name__ == "__main__":
    
    parking_lot = ParkingSystem(num_s = 5, num_m = 5, num_l = 2)
    print("--- Parking Lot Initialized ---")
    
    car1 = Car("DL10CU1234")
    motorcycle1 = Motorcycle("DL0123")
    truck1 = Truck("DL0000")
    
    ticket_car = parking_lot.park_vehicle(car1) 
    ticket_moto = parking_lot.park_vehicle(motorcycle1) 
    ticket_truck = parking_lot.park_vehicle(truck1) 
    
    print("\n--- Current Availability ---")
    print(f"Available S spots: {len(parking_lot.parking_space.available_slots['S'])}")
    print(f"Available M spots: {len(parking_lot.parking_space.available_slots['M'])}")
    print(f"Available L spots: {len(parking_lot.parking_space.available_slots['L'])}")

    import time
    time.sleep(1)    
    
    print("\n--- Vehicle Exit ---")
    
    parking_lot.unpark_vehicle("DL10CU1234")
    
    print("\n--- Availability After Exit ---")
    print(f"Available M spots: {len(parking_lot.parking_space.available_slots['M'])}")
    
    truck3 = Truck("RJ-09-T-3333")
    parking_lot.park_vehicle(truck3)
