#!/usr/bin/python
#Created by Rishabh Mahanta on 01-08-23
#We are supposed to calculate total latency, cycles and CPI in the end for backup of dirty #lines

def convertStringClockFreqToInt(cycles):

	if(type(cycles)!=str):
		raise TypeError("Only Strings are allowed")
		return -1 #Not a string
		
	if('GHz' in cycles):
		cycles=cycles.split('GHz')
		numCycles=int(cycles[0])
		return (numCycles*1e9)
	
	if('MHz' in cycles):
		cycles=cycles.split('MHz')
		numCycles=int(cycles[0])
		return (numCycles*1e6)
		
	if('KHz' in cycles):
		cycles=cycles.split('KHz')
		numCycles=int(cycles[0])
		return numCycles (numCycles*1e3)
		
	return 0 #Doesn't belong to any unit




#calculating total latency for backup of dirty lines
#@param stat_file- path of stats.txt
def totalBackupLatency(stat_file):
	totalLatency=0
	with open(stat_file, 'r') as f:
		for line in f:
		    line = line.strip()
		    if not line:
		    	continue
		    line= line.split()
		    if(len(line))<2:
		    	print("length less than 2")
		    	continue
		    if line[0]=="system.cpu.dcache.dirtyBlocks":
		    	'''
		    	dirty write back latency to nvm per block is taken as 200ns
		    	'''
		    	totalLatency+=(int(line[1]))*200
	return totalLatency

#important note: Latency is assumed to be in nano seconds
#@param-clockfrequency of the cpu/system
#@param-latency to be converted to cycles
def LatencyToCycles(clockFreq,latency):
	#clockFreq should be a string
	if type(clockFreq) is not str:
		raise TypeError("clockFreq should be of str type")
	#clock is converted to int
	clockCycle=convertStringClockFreqToInt(clockFreq)
	convertedCycles=latency*1e-9*clockCycle
	return int(convertedCycles)
	

'''
When a Python script is run directly, the Python interpreter sets the __name__ variable to "__main__", indicating that it is the main entry point of the program.

Here's a common use case for __main__:

Let's say you have a Python script called my_script.py, and it contains some functions and code that you want to use as a module in other scripts. However, you also want to be able to run my_script.py directly to execute some specific actions or tests.
'''	
if __name__ == "__main__":
   filepath="../../m5out/basicmath_small/stats.txt"
   dirtyBackupLatency=totalBackupLatency(filepath)
   print("dirty backup latency is: ",dirtyBackupLatency," ns")   
   numCycles=LatencyToCycles("500MHz",dirtyBackupLatency)
   print("No. of dirty backup cycles are: ",numCycles," cycles")
	
       
    
