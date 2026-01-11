from os.path import dirname, exists
from random import randrange
from rich import print
from rich.progress import Progress
from json import loads
from math import factorial
from math import floor

import numpy as np
import matplotlib.pyplot as plt

import settings.setings as settings

with Progress() as progress:
    # Create progress trackers
    task_create_population = progress.add_task("[cyan]Creating population...", total=settings.population_size)
    task_create_samples = progress.add_task("[cyan]Creating samples...", total=settings.amount_of_samples)
    task_create_sample_plot = progress.add_task("[cyan]Creating sample histogram...", total=5)
    task_create_population_plot = progress.add_task("[cyan]Creating population histogram...", total=5)
    
    population_path = f"{dirname(dirname(__file__))}/settings/population_data.json"
    max_amount_of_ticks = 20

    # Population generation
    population = {}
    if exists(population_path):
        print("[green]Found existing population data[/green]")
        with open(f"{population_path}.json", "r") as population_information_file:
            population = loads(population_information_file.read())
        progress.update(task_create_population, advance=settings.population_size)
    else:
        i = 0
        while i < settings.population_size:
            try:
                population[i] = settings.generate_population_value(randrange(int(settings.x_domain["start"]/settings.x_domain["step"]), int(settings.x_domain["end"]/settings.x_domain["step"]))) * settings.x_domain["step"]
                i += 1
                progress.update(task_create_population, advance=1)
            except Exception as e:
                # print(f"[red]{e.__class__.__name__}: {e}[/red]")
                pass

    population_size = len(population)

    # Check if settings.amount_of_samples if greater than the possible amount of samples
    try:
        max_samples = factorial(population_size)/factorial(population_size-settings.sample_size)/factorial(settings.sample_size)
        if settings.amount_of_samples > max_samples:
            print("[orange]Amount of samples is greater than the maximum number of samples\nSetting amount of samples to max amount of samples[/orange]")
    except OverflowError:
        pass
    pre_samples: list[set[int]] = []
    for i in range(settings.amount_of_samples):
        sample: set[int] = set()
        
        while len(sample) < settings.sample_size:
            sample.add(randrange(0, population_size))

        pre_samples.append(sample)
        progress.update(task_create_samples, advance=0.5)
        
    samples: list[float] = []
    for sample in pre_samples:
        sample_value: float = 0
        
        for index in sample:
            sample_value += population[index]
        
        sample_value /= settings.sample_size
        samples.append(sample_value)
        progress.update(task_create_samples, advance=0.5)

    fig, axd = plt.subplot_mosaic([["left", "right"]])

    new_population = []
    for value in population.values():
        new_population.append(value)

    base_ticks_step = 1
    if (max(new_population)-min(new_population)) > max_amount_of_ticks:
        base_ticks_step = floor((max(new_population)-min(new_population))/max_amount_of_ticks)
        
    bin_value = "auto"
    xticks = np.arange(min(new_population), max(new_population), base_ticks_step)
    if settings.bin_size["population"].__class__ is int:
        bin_value = floor(abs(max(new_population)-min(new_population))/settings.bin_size["population"])
        xticks = np.arange(min(new_population), max(new_population), settings.bin_size["population"])
        if bin_value <= 0:
            bin_value = "auto"

    mean_population = sum(new_population)/len(new_population)
    mean_samples = sum(samples)/len(samples)

    axd["right"].hist(np.array(new_population), bins=bin_value, edgecolor="white")
    progress.update(task_create_population_plot, advance=1)
    axd["right"].set_title(f"Population Distribution (N={settings.population_size}, μ={mean_population:.5f})")
    progress.update(task_create_population_plot, advance=1)
    axd["right"].set(xlim=(min(new_population), max(new_population)), xticks=xticks)
    progress.update(task_create_population_plot, advance=1)
    axd["right"].set_xlabel("Value")
    progress.update(task_create_population_plot, advance=1)
    axd["right"].set_ylabel("Frequency")
    progress.update(task_create_population_plot, advance=1)

    base_ticks_step = 1
    if (max(samples)-min(samples)) > max_amount_of_ticks:
        base_ticks_step = floor((max(samples)-min(samples))/max_amount_of_ticks)

    bin_value = "auto"
    padding = 5
    xticks = np.arange(min(samples)-padding, max(samples)+padding, base_ticks_step)
    if settings.bin_size["samples"].__class__ is int:
        bin_value = floor(abs(max(samples)-min(samples))/settings.bin_size["samples"])
        xticks = np.arange(min(samples), max(samples), settings.bin_size["samples"])
        if bin_value <= 0:
            bin_value = "auto"
        
    axd["left"].hist(np.array(samples), bins=bin_value, edgecolor="white")
    progress.update(task_create_sample_plot, advance=1)
    axd["left"].set_title(f"Sample Distribution ({settings.amount_of_samples} samples, n={settings.sample_size}, μ={mean_samples:.5f}) ({((mean_samples-mean_population)/mean_population)*100:.2f}% error)")
    progress.update(task_create_sample_plot, advance=1)
    axd["left"].set(xlim=(min(samples), max(samples)), xticks=xticks)
    progress.update(task_create_sample_plot, advance=1)
    axd["left"].set_xlabel("Average sample value")
    progress.update(task_create_sample_plot, advance=1)
    axd["left"].set_ylabel("Frequency")
    progress.update(task_create_sample_plot, advance=1)
    
    plt.show()