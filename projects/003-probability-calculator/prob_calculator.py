import copy
import random

class Hat:
    
    def __init__(self, **kwargs):
        self.contents = []
        for key, value in kwargs.items():
            for _ in range(value):
                self.contents.append(key)
    
    def draw(self, balls_to_draw):
        if balls_to_draw >= len(self.contents):
            return self.contents
        
        drawn = []
        for _ in range(balls_to_draw):
            index = random.randint(0, len(self.contents) - 1)
            drawn.append(self.contents.pop(index))
        
        return drawn
    

def experiment(hat: object, expected_balls: dict, num_balls_drawn: int, num_experiments: int):
    count = 0
    for x in range(num_experiments):
        hat_cpy = copy.deepcopy(hat)
        picked_balls = hat_cpy.draw(num_balls_drawn)
        success = True
        for key, value in expected_balls.items():
            if picked_balls.count(key) < value:
                success = False
                break
        if success:
            count += 1

    return count / num_experiments