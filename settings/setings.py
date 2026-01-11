import math
import random

x_domain: dict[str, int|float]= {
    "start": -50, # int
    "end": 50, # int
    "step": 0.1 # float
    }

bin_size: dict[str, float|str]= { # int for bin size, "auto" to let matplotlib choose
    "samples": 1,
    "population": "auto"
    }

population_size: int = 10000 # int
sample_size: int = 500 # int
amount_of_samples: int = 10000 # int

# If true, the program will ignore plotting and repeat the simulation for a specified amount of times
# then it will output a json file with the results of each simulation
simulation = True # bool
simulation_times = 1000 # int

def generate_population_value(x: float):
    """
    A coded function that will generate a possible value for the population
    
    :param x: Input value for the function.
    :type x: float
    """
    output_number: float = 0
    
    # function here, "output_number" should be modified
    output_number = x**2
    
    if abs(output_number) > 1e3 or abs(output_number) < 1:
        raise ValueError("Implemented bounds")
    
    return output_number