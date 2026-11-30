
#Helper function to read stats from a python file. Takes stat_file path as input
def read_stats_from_file(stat_file):
	#converts the stats to a dictionary
    stats = {}
    with open(stat_file, 'r') as f:
        for line in f:
            line = line.strip()
            if not line:
            	#print("not line")
            	continue
            #print("It is a line")
            line= line.split()
            if(len(line))<2:
            	print("length less than 2")
            	continue
            if(line[1].isalpha()):
            	continue
            stats[line[0]] = float(line[1])
    return stats

# Replace 'stats_file' with the path to your stat file (e.g., 'stats.txt')
#stats_file = 'stats.txt'
#stats = read_stats_from_file(stats_file)

# Now you can access the statistics directly from the 'stats' dictionary
# For example, to print the 'sim_insts' statistic
#print("Keys are: ",stats.keys())
#print("lenght of keys: ",len(stats.keys()))
#print("Instructions Executed:", stats['simInsts'])
