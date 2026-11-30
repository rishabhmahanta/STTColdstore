import m5
from m5.objects import *
import argparse

#So that it can find the common folder
m5.util.addToPath("../")

from common.Caches import *
from common.Options import *
from common.Utility import *
from common.ReadFile import read_stats_from_file

parser = argparse.ArgumentParser(description='A system with L1 cache and L2 cache with STT.')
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

#In STT-Backstore we are creating L2 Cache for the scratchpad memory
system.l2bus = L2XBar()
system.cpu.icache.connectBus(system.l2bus)
system.cpu.dcache.connectBus(system.l2bus)

system.l2cache = L2Cache(parser)
system.l2cache.connectCPUSideBus(system.l2bus)
# Create a memory bus
system.membus = SystemXBar()
# Connect the L2 cache to the memory bus
system.l2cache.connectMemSideBus(system.membus)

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
# Set the command plus the input and output if the exist
#--cmd flag takes the whole list of command line arguments as a string. Make sure to convert #that string to a list.
cmd=parser.cmd+" "+parser.input+" "+parser.output+" "+parser.options

# cmd is a list which begins with the executable (like argv)
process.cmd = cmd.split()

#pass the only the executable portion from the command list
process.executable=cmd.split()[0]

#if the binary executable benchmark has inputs then use output flag
if(parser.input!=""):
	process.input=parser.input

#if the binary executable benchmark has output then use output flag
if(parser.output!=""):
	process.output=parser.output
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

checkpointCounter=1
numCycles=0
simInsts=0
#SimInsts at which power fails in an intermittent system(counted in simInsts)
pfInterval=2000000
totalDirtyBlocks=0 #Calculating Total backup of dirty blocks taken throughout the simulation
#Total backup of dirty blocks taken before cache reconfiguration throughout the simulation
totalPreThresholdDirtyBlocks=0
exit_event=m5.simulate(ticksForCheckpointing)
#simstats=m5.stats.gem5stats.get_simstat(root)
while(exit_event.getCause()!="exiting with last active thread context"):
	#print("checkpoint ",checkpointCounter,":")

	#dumps the statistics so that we can read from stats.txt file. Otherwise, 
	#we can read only after gem5 has stopped execution 
	#and we won't be able to look at stats from the source code.
	#m5.stats.dump()
	#stats are read from the stat dump
	#stats=read_stats_from_file("m5out/basicmath_small/stats.txt")
	#Taking checkpoints at approximately every powerfailure intervals 		   
        if(root.system.cpu.resolveStat("numCycles").value>=pfInterval*checkpointCounter):
        	m5.stats.dump()
	        totalDirtyBlocks+=system.cpu.dcache.resolveStat("dirtyBlocks").value	        
	        checkpointCounter+=1
	        
	#print("ticks for checkpointing value: %i" % (ticksForCheckpointing))
        exit_event=m5.simulate(ticksForCheckpointing)

#Taking count of dirty blocks when cache behaved as write-back
#totalPreThresholdDirtyBlocks+=system.cpu.dcache.resolveStat("dirtyBlocksPreThreshold").value
print("Exiting @ tick %i because %s" % (m5.curTick(), exit_event.getCause()))
print("No. of checkpoints taken: ",checkpointCounter)
print("Average no. of dirty blocks in a backup", totalDirtyBlocks/checkpointCounter)
#print("Average no. of pre-threshold dirty blocks in a backup", totalPreThresholdDirtyBlocks/checkpointCounter)
print("Total dirty Blocks backed up through the whole simulation: ",totalDirtyBlocks)
#print("Total pre-Threshold dirty blocks: ",totalPreThresholdDirtyBlocks)
simInsts=root.resolveStat("simInsts").value
CPI= root.system.cpu.resolveStat("numCycles").value/simInsts
replacements= root.system.cpu.dcache.resolveStat("replacements").value
misses= root.system.cpu.dcache.resolveStat("overallMisses").total
main_mem_writebacks= root.system.mem_ctrl.dram.resolveStat("bytesWritten").total
L1_writebacks= root.system.cpu.dcache.resolveStat("writebacks").total
print("CPI: ",CPI)
with open("output.txt", "at") as f:
    f.write('\n\n')
    f.write(str(cmd.split()[0])+'\n')
    f.write("No. of checkpoints taken: ") #storing output in a file
    f.write(str(checkpointCounter)+ '\n')
    f.write("Average no. of dirty blocks in a backup: "+ str(totalDirtyBlocks/checkpointCounter)+'\n')
    f.write("Total dirty Blocks backed up through the whole simulation: "+ str(totalDirtyBlocks)+'\n')
    f.write("CPI: "+ str(CPI) + '\n')
    f.write("L1 data cache replacements: "+ str(replacements) + '\n')
    f.write("L1 data Misses: " + str(misses) + '\n')
    f.write("Bytes written to main memory: "+ str(main_mem_writebacks)+ '\n')
    f.write("Total writebacks from L1 cache: "+ str(L1_writebacks)+ '\n')
    f.write("-----------------------------------------------------------------")



