Computer Architecture Sandbox

A Python-based computer architecture project featuring a MARIE simulator and a memory paging calculator. This project explores fundamental computer architecture concepts, including instruction execution, CPU registers, memory addressing, paging, address translation, and memory fragmentation.

Project Overview

This project consists of two main components:

MARIE Simulator: A Python implementation of a simplified MARIE computer architecture, including an assembler, CPU instruction execution, memory operations, and RTL-style execution logging.
Paging Calculator: A Python module for performing memory paging calculations, constructing page tables, translating logical addresses into physical addresses, and calculating memory fragmentation.
1. MARIE Simulator

The MARIE simulator implements a simplified version of the MARIE (Machine Architecture that is Really Intuitive Easy) computer architecture.

It includes a CPU emulator and an assembler that converts MARIE assembly instructions into machine code.

Features
16-bit accumulator-based CPU.
4096 memory locations.
Instruction fetch, decode, and execution.
CPU registers: AC, IR, MAR, MBR, and PC.
Arithmetic operations: ADD and SUBT.
Direct and indirect memory addressing.
Conditional branching and jump instructions.
Input and output operations.
RTL-style execution trace.
Supported Instructions
Opcode	Instruction	Description
0	JnS	Jump and store return address
1	Load	Load value into AC
2	Store	Store AC in memory
3	Add	Add memory value to AC
4	Subt	Subtract memory value from AC
5	Input	Read input into AC
6	Output	Display AC
7	Halt	Stop execution
8	Skipcond	Conditional skip
9	Jump	Unconditional jump
A	Clear	Clear AC
B	AddI	Indirect addition
C	JumpI	Indirect jump
D	LoadI	Indirect load
E	StoreI	Indirect store
Example Assembly Program

The included demonstration program, sum_to_n.mas, calculates the sum of integers from 1 to N.

For example, when the input is 5:

text
Input: 5
Output: 15


The calculation is:

text
1 + 2 + 3 + 4 + 5 = 15

MARIE.js Simulation

The following screenshot shows the sum_to_n program running in the MARIE.js simulator.

It demonstrates the assembly instructions, RTL execution log, CPU registers, memory contents, and successful program termination.

!MARIE.js Simulation

2. Paging Calculator

The paging module implements fundamental operating system memory management calculations using Python.

Features
Calculate the number of pages required for a given memory size.
Calculate page offset bits.
Calculate internal fragmentation.
Calculate fixed partition waste.
Construct a page table using available physical frames.
Translate logical addresses into physical addresses.
Available Functions
Function	Description
pages_needed()	Calculates the number of pages required.
offset_bits()	Calculates the number of offset bits.
internal_fragmentation()	Calculates unused memory in the allocated pages.
fixed_partition_waste()	Calculates unused space in a fixed partition.
build_page_table()	Constructs a page table using available frames.
translate()	Translates a logical address into a physical address.
Example Usage
python
from paging.paging import (
    pages_needed,
    offset_bits,
    internal_fragmentation,
    build_page_table,
    translate
)

memory_size = 10000
page_size = 4096

print("Pages required:", pages_needed(memory_size, page_size))
print("Offset bits:", offset_bits(page_size))
print("Internal fragmentation:",
      internal_fragmentation(memory_size, page_size))

free_frames = [5, 9, 7]
page_table = build_page_table(memory_size, page_size, free_frames)

logical_address = 9999
physical_address = translate(logical_address, page_table, page_size)

print("Page table:", page_table)
print("Physical address:", physical_address)

Expected Output
text
Pages required: 3
Offset bits: 12
Internal fragmentation: 2288
Page table: {0: 5, 1: 9, 2: 7}
Physical address: 30479

3. Project Structure
text
computer-architecture-sandbox/
│
├── README.md
├── run_marie.py
│
├── marie/
│   ├── __init__.py
│   ├── cpu.py
│   ├── assembler.py
│   └── programs/
│       └── sum_to_n.mas
│
├── paging/
│   ├── __init__.py
│   └── paging.py
│
├── tests/
│   ├── test_marie.py
│   └── test_paging.py
│
└── screenshots/
    └── marie-simulation.png

4. Getting Started
Requirements
Python 3.8 or later.
pip.
pytest (for running tests).

bash
python run_marie.py marie/programs/sum_to_n.mas 5


The simulator executes the assembly program and displays the RTL execution trace and final output.

Expected final output:

text
Output: [15]

Use the Paging Calculator

Import the required functions from the paging module and use them in your Python code.

See the example in the Paging Calculator section above.

5. Running Tests

Install pytest:

bash
pip install pytest


Run the test suite from the project root:

bash
python -m pytest -v


The tests cover the MARIE simulator and paging calculations.

6. Concepts Demonstrated

This project explores several fundamental computer architecture and memory management concepts:

CPU organisation and registers.
Instruction fetch, decode, and execution.
Machine instructions and assembly language.
Memory addressing and indirect addressing.
Register Transfer Language (RTL).
Logical and physical addresses.
Memory paging and page tables.
Page offsets and fragmentation.
Physical frame allocation.
7. Technologies Used
Python – CPU simulation, assembler, and paging calculations.
MARIE.js – Visual assembly simulation and execution.
Pytest – Automated testing.
Git & GitHub – Version control and project hosting.

Computer Architecture Sandbox — Exploring CPU execution and memory management through Python implementations.