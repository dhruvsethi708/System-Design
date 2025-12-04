from enum import Enum
from abc import ABC, abstractmethod


# ---------- ENUMS ----------
class Direction(Enum):
    UP = 1
    DOWN = 2
    IDLE = 3


class DoorAction(Enum):
    OPEN = 1
    CLOSE = 2


# ---------- ABSTRACT BASE CLASSES ----------
class Button(ABC):
    @abstractmethod
    def press(self):
        pass


class Panel(ABC):
    @abstractmethod
    def show_status(self):
        pass


# ---------- DOOR ----------
class Door:
    def __init__(self):
        self.state = DoorAction.CLOSE

    def open(self):
        print("🚪 Door Opening...")
        self.state = DoorAction.OPEN

    def close(self):
        print("🚪 Door Closing...")
        self.state = DoorAction.CLOSE


# ---------- DISPLAY ----------
class Display:
    def __init__(self):
        self.current_floor = 0
        self.direction = Direction.IDLE

    def show(self):
        print(f"📟 Floor: {self.current_floor}, Direction: {self.direction.name}")


# ---------- BUTTONS ----------
class ElevatorButton(Button):
    def __init__(self, floor):
        self.floor = floor
        self.is_pressed = False

    def press(self):
        self.is_pressed = True
        print(f"🆙 Button for floor {self.floor} pressed")


class HallButton(Button):
    def __init__(self, direction):
        self.direction = direction
        self.is_pressed = False

    def press(self):
        self.is_pressed = True
        print(f"🏢 Hall button {self.direction.name} pressed")


# ---------- PANELS ----------
class InsidePanel(Panel):
    def __init__(self, total_floors):
        self.floor_buttons = [ElevatorButton(i) for i in range(total_floors)]

    def press_floor_button(self, floor):
        self.floor_buttons[floor].press()

    def show_status(self):
        pressed = [b.floor for b in self.floor_buttons if b.is_pressed]
        print(f"Pressed floor buttons: {pressed}")


class OutsidePanel(Panel):
    def __init__(self):
        self.hall_up = HallButton(Direction.UP)
        self.hall_down = HallButton(Direction.DOWN)

    def request_up(self):
        self.hall_up.press()

    def request_down(self):
        self.hall_down.press()

    def show_status(self):
        print(f"Up pressed: {self.hall_up.is_pressed}, Down pressed: {self.hall_down.is_pressed}")


# ---------- ELEVATOR ----------
class Elevator:
    def __init__(self, id, total_floors):
        self.id = id
        self.door = Door()
        self.display = Display()
        self.panel = InsidePanel(total_floors)
        self.current_floor = 0
        self.direction = Direction.IDLE

    def move_to_floor(self, target_floor):
        print(f"\n🚀 Elevator {self.id} moving from floor {self.current_floor} to {target_floor}")
        self.display.direction = Direction.UP if target_floor > self.current_floor else Direction.DOWN
        self.display.show()
        self.current_floor = target_floor
        self.display.current_floor = target_floor
        self.display.direction = Direction.IDLE
        print(f"✅ Elevator {self.id} reached floor {target_floor}")
        self.door.open()
        self.door.close()


# ---------- FLOOR ----------
class Floor:
    def __init__(self, number):
        self.number = number
        self.panel = OutsidePanel()


# ---------- SINGLETON CONTROLLER ----------
class ElevatorSystem:
    _instance = None

    def __new__(cls, num_elevators=2, num_floors=10):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance.elevators = [Elevator(i, num_floors) for i in range(num_elevators)]
            cls._instance.floors = [Floor(i) for i in range(num_floors)]
        return cls._instance

    def request_elevator(self, floor_number, direction):
        print(f"\n📩 Request received at floor {floor_number} going {direction.name}")
        # Simple dispatch: pick first elevator (can replace with nearest-elevator logic)
        elevator = self.elevators[0]
        elevator.move_to_floor(floor_number)
        return elevator
        

# ---------- MAIN METHOD ----------
if __name__ == "__main__":
    system = ElevatorSystem(num_elevators=2, num_floors=5)

    # Scenario 1: Someone presses UP at floor 2
    floor_2 = system.floors[2]
    floor_2.panel.request_up()
    elevator = system.request_elevator(2, Direction.UP)

    # Scenario 2: Inside elevator, press floor 4
    elevator.panel.press_floor_button(4)
    elevator.move_to_floor(4)
