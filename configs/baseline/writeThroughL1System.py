import m5
from m5.objects import *
import argparse

#So that it can find the common folder
m5.util.addToPath("../")

from common.Caches import *
from common.Options import *

parser = argparse.ArgumentParser(description='A simple system with only L1 cache.')
#This is function from Options.py file. This specifies the command line arguments.
addCommonOptions(parser)
addSEOptions(parser)

#To parse all the given command line arguments
parser= parser.parse_args()

# create the system we are going to simulate
system = System()

#By default, argparse generates the attribute name for an argument based on the option strings #provided. It replaces any hyphens ("-") in the option strings with underscores ("_") and #assigns the value to the corresponding attribute. This behavior helps to handle command-line #arguments conveniently, as hyphens are not valid characters for attribute names in Python.

# Set the clock frequency of the system (and all of its children)
system.clk_domain = SrcClockDomain()
system.clk_domain.clock = parser.sys_clock
system.clk_domain.voltage_domain = VoltageDomain()

# Set up the system
system.mem_mode = "timing"  # Use timing accesses
system.mem_ranges = [AddrRange(parser.mem_size)]  # Create an address range

#Make sure the benchmark you run should be cross-compiled in specific ISA
# Create a simple CPU
system.cpu = ArmTimingSimpleCPU()

# Create an L1 instruction and data cache
system.cpu.icache = L1_ICache(parser)
system.cpu.dcache = L1_DCache(parser)

# Connect the instruction and data caches to the CPU
system.cpu.icache.connectCPU(system.cpu)
system.cpu.dcache.connectCPU(system.cpu)

# Create a memory bus
system.membus = SystemXBar()

# Connect the instruction and data caches to the memory bus
system.cpu.icache.connectBus(system.membus)
system.cpu.dcache.connectBus(system.membus)

# create the interrupt controller for the CPU
system.cpu.createInterruptController()

# Create a DDR3 memory controller
system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR3_1600_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

# Connect the system up to the membus
system.system_port = system.membus.cpu_side_ports

system.workload = SEWorkload.init_compatible(parser.cmd)

# Create a process for a simple "Hello World" application
process = Process()
# Set the command
# cmd is a list which begins with the executable (like argv)
process.cmd = [parser.cmd]
# Set the cpu to use the process as its workload and create thread contexts
system.cpu.workload = process
system.cpu.createThreads()

# set up the root SimObject and start the simulation
root = Root(full_system=False, system=system)
# instantiate all of the objects we've created above
m5.instantiate()

print("Beginning simulation!")
exit_event = m5.simulate()
print("Exiting @ tick %i because %s" % (m5.curTick(), exit_event.getCause()))

