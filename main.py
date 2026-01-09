from os.path import dirname, exists
from random import randrange
from rich import print
from json import loads
from math import factorial
from math import floor

import numpy as np
import matplotlib.pyplot as plt

import settings.setings as settings

population_path = f"{dirname(dirname(__file__))}/settings/population_data.json"

# Population generation
population = {}
if exists(population_path):
    print("[green]Found existing population data[/green]")
    with open(f"{population_path}.json", "r") as population_information_file:
        population = loads(population_information_file.read())
else:
    print("[green]Creating new population data[/green]")
    for i in range(settings.population_size):
        population[i] = settings.generate_population_value(randrange(int(settings.x_domain["start"]/settings.x_domain["step"]), int(settings.x_domain["end"]/settings.x_domain["step"]))) * settings.x_domain["step"]

population_size = len(population)

# Check if settings.amount_of_samples if greater than the possible amount of samples
max_samples = factorial(population_size)/factorial(population_size-settings.sample_size)/factorial(settings.sample_size)
if settings.amount_of_samples > max_samples:
    print("[orange]Amount of samples is greater than the maximum number of samples\nSetting amount of samples to max amount of samples[/orange]")

print("[green]Creating samples[/green]")
pre_samples: list[set[int]] = []
for i in range(settings.amount_of_samples):
    sample: set[int] = set()
    
    while len(sample) < settings.sample_size:
        sample.add(randrange(0, population_size))

    pre_samples.append(sample)
    
samples: list[float] = []
for sample in pre_samples:
    sample_value: float = 0
    
    for index in sample:
        sample_value += population[index]
    
    sample_value /= settings.sample_size
    samples.append(sample_value)

fig, axd = plt.subplot_mosaic([["left", "right"]])

print("[green]Plotting sample distribution[/green]")

bin_value = "auto"
padding = 5
xticks = np.arange(min(samples)-padding, max(samples)+padding)
if settings.bin_size["samples"].__class__ is int:
    padding = settings.bin_size["samples"] * 2
    bin_value = floor(abs(max(samples)-min(samples))/settings.bin_size["samples"])
    xticks = np.arange(min(samples)-padding, max(samples)+padding, settings.bin_size["samples"])
    if bin_value <= 0:
        bin_value = "auto"
    
axd["left"].hist(np.array(samples), bins=bin_value, edgecolor="white")
axd["left"].set_title(f"Sample Distribution ({settings.amount_of_samples} samples, n={settings.sample_size}, μ={sum(samples)/len(samples):.5f})")
axd["left"].set(xlim=(min(samples)-padding, max(samples)+padding), xticks=xticks)
axd["left"].set_xlabel("Average sample value")
axd["left"].set_ylabel("Frequency")

print("[green]Plotting population distribution[/green]")

new_population = []
for value in population.values():
    new_population.append(value)
    
bin_value = "auto"
xticks = np.arange(min(new_population), max(new_population))
if settings.bin_size["population"].__class__ is int:
    bin_value = floor(abs(max(new_population)-min(new_population))/settings.bin_size["population"])
    xticks = np.arange(min(new_population), max(new_population), settings.bin_size["population"])
    if bin_value <= 0:
        bin_value = "auto"
    
axd["right"].hist(np.array(new_population), bins=bin_value, edgecolor="white")
axd["right"].set_title(f"Population Distribution (N={settings.population_size}, μ={sum(new_population)/len(new_population):.5f})")
axd["right"].set(xlim=(min(new_population), max(new_population)), xticks=xticks)
axd["left"].set_xlabel("Value")
axd["right"].set_ylabel("Frequency")

print("[green]Showing plots[/green]")
plt.show()