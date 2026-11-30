import m5
from m5.objects import *
from caches import *

system = System()

#specify clock and clock voltage domains
system.clk_domain = SrcClockDomain()
system.clk_domain.clock = '1GHz'
system.clk_domain.voltage_domain = VoltageDomain()

#specify specifications of main memory
system.mem_mode = 'timing'
system.mem_ranges = [AddrRange('512MB')]

#specify cpu
system.cpu = X86TimingSimpleCPU()

#create the L1 caches
system.cpu.icache = L1ICache()
system.cpu.dcache = L1DCache()

#connect the caches to the CPU ports with the helper function we created.
system.cpu.icache.connectCPU(system.cpu)
system.cpu.dcache.connectCPU(system.cpu)

#create the system-wide memory bus
system.membus = SystemXBar()

#connect L1ICache and L1DCache to system bus
system.cpu.icache.connectBus(system.membus)
system.cpu.dcache.connectBus(system.membus)

#we need to connect up a few other ports to make sure that our system will function correctly. We need to create an I/O controller on the CPU and connect it to the memory bus. 
system.cpu.createInterruptController()

#Connecting the PIO and interrupt ports to the memory bus is an x86-specific requirement. Other ISAs (e.g., ARM) do not require these 3 extra lines.
system.cpu.interrupts[0].pio = system.membus.mem_side_ports
system.cpu.interrupts[0].int_requestor = system.membus.cpu_side_ports
system.cpu.interrupts[0].int_responder = system.membus.mem_side_ports

#we need to connect a special port in the system up to the membus. This port is a functional-only port to allow the system to read and write memory.
system.system_port = system.membus.cpu_side_ports

#we need to create a memory controller and connect it to the membus. For this system, we’ll use a simple DDR3 controller and it will be responsible for the entire memory range of our system.
system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR3_1600_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

#we have to create the process (another SimObject). Then we set the CPU to use the process as it’s workload, and finally create the functional execution contexts in the CPU.
binary = '/home/rishabh/Personal_data-20230121T055514Z-001/Personal_data/IITG_PHD/phdWork/gem5_Rishabh/benchmarks/mibench-master/automotive/basicmath/basicmath_small'

# for gem5 V21 and beyond
system.workload = SEWorkload.init_compatible(binary)

process = Process()
process.cmd = [binary]
system.cpu.workload = process
system.cpu.createThreads()

#we need to do is instantiate the system and begin execution
root = Root(full_system = False, system = system)
m5.instantiate()

print("Beginning simulation!")
exit_event = m5.simulate()
print('Exiting @ tick {} because {}'.format(m5.curTick(), exit_event.getCause()))

