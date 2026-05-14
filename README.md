# gen.py — Random Task Picker

## Overview

**gen.py** is a simple command-line Python script that selects one or more random tasks from a list. Each task must be on its own line in a text file.

The script can read tasks from:

- A text file  
- Standard input (**stdin**)  

It supports selecting multiple tasks, allowing repeats, and using a fixed random seed for reproducibility.

## Requirements

- Python **3.7+**
- No external libraries required (uses only standard library modules):
  - `argparse`
  - `random`
  - `sys`
  - `pathlib`

## Usage

### Pick one random task from a file
python random.py Data/tasks.txt

### Picks 5 tasks and Allows repreats
python random.py -n 5 --allow-repeats tasks.txt

file => Path to the task file, or - for stdin (default: stdin)
-n => --count	Number of tasks to select (default: 1)
--allow-repeats	=> Allow selecting the same task multiple times
--seed => Set random seed for reproducible results