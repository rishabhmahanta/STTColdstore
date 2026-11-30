import m5
from m5.objects import *
import argparse

#So that it can find the common folder
m5.util.addToPath("../")

from common.Caches import *
from common.Options import *
from common.Utility import *
from common.ReadFile import read_stats_from_file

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

#setting up cpu clock
system.cpu.clk_domain=SrcClockDomain()
system.cpu.clk_domain.clock=parser.cpu_clock
system.cpu.clk_domain.voltage_domain = VoltageDomain()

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

# Create an NVM memory controller
system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = NVM_2400_1x64() #Used NVM main memory
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

# Connect the system up to the membus
system.system_port = system.membus.cpu_side_ports

system.workload = SEWorkload.init_compatible(parser.cmd)

# Create a process for the application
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

#cyclesToTick() converts GivenCycles to ticks. imported function from common.Utility
ticksForCheckpointing= cyclesToTick(parser.sys_clock, 1e12,4e6)
'''
while (True):
	
	exit_event=m5.simulate(ticksForCheckpointing)
	if(exit_event.getCause()=="exiting with last active thread context"):
		break
'''

checkpointCounter=1
#SimInsts at which power fails in an intermittent system(counted in simInsts)
powerFailureInterval=2000000
exit_event=m5.simulate(ticksForCheckpointing)
simstats=m5.stats.gem5stats.get_simstat(root)
while(exit_event.getCause()!="exiting with last active thread context"):
	#print("checkpoint ",checkpointCounter,":")
	
	#dumps the statistics so that we can read from stats.txt file. Otherwise, 
	#we can read only after gem5 has stopped execution 
	#and we won't be able to look at stats from the source code.
	m5.stats.dump()
	#stats are read from the stat dump
	stats=read_stats_from_file("m5out/basicmath_small/stats.txt")
	print(simstats.system.cpu)
	#Taking checkpoints at approximately every powerfailure intervals 
	if(root.resolveStat("simInsts").value>=powerFailureInterval*checkpointCounter):	
		print("simInstructions are: ",stats['simInsts'])
		print("l1 dcache dirty blocks count are: ",
		stats['system.cpu.dcache.dirtyBlocks'])
		m5.stats.dump()
		checkpointCounter+=1
	#print("ticks for checkpointing value: %i" % (ticksForCheckpointing))
	exit_event=m5.simulate(ticksForCheckpointing)

print("Exiting @ tick %i because %s" % (m5.curTick(), exit_event.getCause()))
print("No. of checkpoints taken: ",checkpointCounter)

