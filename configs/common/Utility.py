'''
Utility.py
created by Rishabh Mahanta on 23/07/23 
'''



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

'''	
cyclesToTick() converts GivenCycles to ticks. clockFreq is in strings so it is converted to an integer by using the helper function convertStringClockFreqToInt(). tickFreq is no. of ticks in a second.
'''
		
def cyclesToTick(clockFreq,tickFreq,GivenCycles):

	clockFreq=convertStringClockFreqToInt(clockFreq)
	if(clockFreq<=0):
		raise ValueError("Clock frequency can't be less than 0")
	ResultantTicks=(int)((tickFreq*GivenCycles)/clockFreq)
	return ResultantTicks
	
	
