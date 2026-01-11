import math
import random

x_domain: dict[str, int|float]= {
    "start": -1000, # int
    "end": 1000, # int
    "step": 0.1 # float
    }

bin_size: dict[str, float|str]= { # int for bin size, "auto" to let matplotlib choose
    "samples": 0.05,
    "population": "auto"
    }

population_size: int = 100000 # int
sample_size: int = 500 # int
amount_of_samples: int = 100000 # int

def generate_population_value(x: float):
    """
    A coded function that will generate a possible value for the population
    
    :param x: Input value for the function.
    :type x: float
    """
    output_number: float = 0
    
    # function here, "output_number" should be modified
    output_number = x * math.sin(random.randrange(-int(abs(x))-1, int(abs(x))+1, (int(abs(x))+1)*100)/100)
    
    if abs(output_number) > 1e3 or abs(output_number) < 1:
        raise ValueError("Implemented bounds")
    
    return output_number