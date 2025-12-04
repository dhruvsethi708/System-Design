from abc import ABC, abstractmethod

# --- Strategy Interface for Walk ---
class WalkableRobot(ABC):
    @abstractmethod
    def walk(self):
        pass

class NormalWalk(WalkableRobot):
    def walk(self):
        print("Walking normally...")

class NoWalk(WalkableRobot):
    def walk(self):
        print("Cannot walk.")


# --- Strategy Interface for Talk ---
class TalkableRobot(ABC):
    @abstractmethod
    def talk(self):
        pass

class NormalTalk(TalkableRobot):
    def talk(self):
        print("Talking normally...")

class NoTalk(TalkableRobot):
    def talk(self):
        print("Cannot talk.")


# --- Strategy Interface for Fly ---
class FlyableRobot(ABC):
    @abstractmethod
    def fly(self):
        pass

class NormalFly(FlyableRobot):
    def fly(self):
        print("Flying normally...")

class NoFly(FlyableRobot):
    def fly(self):
        print("Cannot fly.")


# --- Robot Base Class ---
class Robot(ABC):
    def __init__(self, walk_behavior: WalkableRobot, 
                 talk_behavior: TalkableRobot, 
                 fly_behavior: FlyableRobot):
        self.walk_behavior = walk_behavior
        self.talk_behavior = talk_behavior
        self.fly_behavior = fly_behavior

    def walk(self):
        self.walk_behavior.walk()

    def talk(self):
        self.talk_behavior.talk()

    def fly(self):
        self.fly_behavior.fly()

    @abstractmethod
    def projection(self):
        pass


# --- Concrete Robot Types ---
class CompanionRobot(Robot):
    def projection(self):
        print("Displaying friendly companion features...")


# --- Example Usage ---
if __name__ == "__main__":
    # Companion robot that can walk, talk but not fly
    robot1 = CompanionRobot(NormalWalk(), NormalTalk(), NoFly())
    robot1.walk()       # Walking normally...
    robot1.talk()       # Talking normally...
    robot1.fly()        # Cannot fly.
    robot1.projection() # Displaying friendly companion features...

    print("\n--- Changing behavior dynamically ---")
    # Change fly behavior at runtime
    robot1.fly_behavior = NormalFly()
    robot1.fly()        # Flying normally...
