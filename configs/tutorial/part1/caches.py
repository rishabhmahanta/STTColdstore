from m5.objects import Cache

#We will assign values of attributes which don't have default values in BaseCache class from which Cache class inherits
# Some specific options for caches
# For all options see src/mem/cache/BaseCache.py

# Making L1 cache
class L1Cache(Cache):
    assoc = 2
    tag_latency = 2
    data_latency = 2
    response_latency = 2
    mshrs = 4
    tgts_per_mshr = 20

    def connectCPU(self, cpu):
    # need to define this in a base class!
    	raise NotImplementedError

    def connectBus(self, bus):
    	self.mem_side = bus.cpu_side_ports

#Creating L1I and L1D caches from parent L1Cache
class L1ICache(L1Cache):
    size = '16kB'
    def connectCPU(self, cpu):
        self.cpu_side = cpu.icache_port

class L1DCache(L1Cache):
    size = '64kB'
    def connectCPU(self, cpu):
        self.cpu_side = cpu.dcache_port

#Creating L2 cache
class L2Cache(Cache):
    size = '256kB'
    assoc = 8
    tag_latency = 20
    data_latency = 20
    response_latency = 20
    mshrs = 20
    tgts_per_mshr = 12
    def connectCPUSideBus(self, bus):
    	self.cpu_side = bus.mem_side_ports

    def connectMemSideBus(self, bus):
        self.mem_side = bus.cpu_side_ports

