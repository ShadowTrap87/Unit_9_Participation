import random

class Die:
    def __init__(self, slides = 6):
        """Initialize a new Die instance.

        Args:
            slides (int, optional): The amount of sides on 
            the die. Defaults to 6.
        """
        self.sides = sides
    
    def roll_die(self):
        """Rolls the die and print a random number between 
        1 and the number of sides
        """
        print(random.randint(1, self.sides))

die = Die()

for _ in range(10):
    die.roll_die()