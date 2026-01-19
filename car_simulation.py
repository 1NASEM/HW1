class Car:
    def __init__(self, position):
        self.position = position
        self.speed = 1
        self.steering_angle = 0

    def steer(self, angle):
        self.steering_angle = angle

    def update_position(self):
        self.position = self.position + self.steering_angle

class LaneSensor:
    def get_lane_offset(self, car_position):
        center = 0
        offset = car_position - center
        return offset

class Controller:
    def decide_steering(self, offset):
        if offset > 0:
            return -0.5
        elif offset < 0:
            return 0.5
        else:
            return 0

my_car = Car(5)
sensor = LaneSensor()
brain = Controller()

for i in range(20):
    offset = sensor.get_lane_offset(my_car.position)
    new_angle = brain.decide_steering(offset)
    my_car.steer(new_angle)
    my_car.update_position()
    print("Step", i + 1, "| Car Position:", my_car.position)
