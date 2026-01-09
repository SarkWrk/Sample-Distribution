import math

x_domain: dict[str, int|float]= {
    "start": 0, # int
    "end": 100, # int
    "step": 0.1 # float
    }

bin_size: dict[str, float|str]= { # int for bin size, "auto" to let matplotlib choose
    "samples": 2,
    "population": "auto"
    }

population_size: int = 10000 # int
sample_size: int = 35 # int
amount_of_samples: int = 100000 # int

def generate_population_value(x: float):
    """
    A coded function that will generate a possible value for the population
    
    :param x: Input value for the function.
    :type x: float
    """
    output_number: float = 0
    
    # function here, "output_number" should be modified
    output_number = x**.5
    
    return output_number