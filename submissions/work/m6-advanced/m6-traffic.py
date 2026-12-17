from enum import Enum


class Light(Enum):
    RED = "red"
    GREEN = "green"
    AMBER = "amber"

    def next(self):
        sequence = {
            Light.RED: Light.GREEN,
            Light.GREEN: Light.AMBER,
            Light.AMBER: Light.RED
        }
        return sequence[self]

    @property
    def seconds(self):
        duration = {
            Light.RED: 30,
            Light.GREEN: 25,
            Light.AMBER: 5
        }
        return duration[self]


light = Light.RED
for _ in range(4):
    print(light.name, light.seconds)
    light = light.next()