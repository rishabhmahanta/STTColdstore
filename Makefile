#This is the complete makefile for many benchmarks. Just copy and paste to other makefiles. Its taken from Dynacache.

benchmarks: basicmath_large qsort_large susan shaLarge fftLarge crc32Large stringSearchLarge dijkstra bitcount copy

bench2: basicmath_large qsort_large shaLarge crc32Large stringSearchLarge dijkstra basicmath_small qsort_small rijndael copy 

benchmarksensitivity: basicmath_large qsort_large fftLarge dijkstra copy

all: $(benchmarks)

basicmath_small: makeStatsDirBasicmath_small
	build/ARM/gem5.opt --outdir=m5out/basicmath_small configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB' --cmd='configs/benchmarks/MiBench_ARM/automotive/basicmath/basicmath_small' --input='' --output='' --options=''

basicmath_large: makeStatsDirBasicmath_large
	build/ARM/gem5.opt --outdir=m5out/basicmath_large configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB' --cmd='configs/benchmarks/MiBench_ARM/automotive/basicmath/basicmath_large' --input='' --output='' --options=''

qsort_small: makeStatsDirqsort_small
	build/ARM/gem5.opt --outdir=m5out/qsort_small configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB' --cmd='configs/benchmarks/MiBench_ARM/automotive/qsort/qsort_small' --input='configs/benchmarks/MiBench_ARM/automotive/qsort/input_small.dat' --output='output_small.txt' --options=''
	
qsort_large: makeStatsDirqsort_large
	build/ARM/gem5.opt --outdir=m5out/qsort_large configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB' --cmd='configs/benchmarks/MiBench_ARM/automotive/qsort/qsort_large' --input='configs/benchmarks/MiBench_ARM/automotive/qsort/input_large.dat' --output='output_large.txt' --options=''
	
susan: makeDirSusanSmoothing
	build/ARM/gem5.opt --outdir=m5out/susanSmoothing configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/automotive/susan/susan' --input='configs/benchmarks/MiBench_ARM/automotive/susan/input_large.pgm' --output='output_large.smoothing.pgm' --options='-s'

#warning: got segfault earlier
lameLarge: makeDirlameLarge
	build/ARM/gem5.opt --outdir=m5out/susanSmoothing configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/consumer/lame/lame3.70/lame' --input='configs/benchmarks/MiBench_ARM/consumer/lame/large.wav' --output='output_large.mp3' --options=''

shaLarge: makeDirshaLarge
	build/ARM/gem5.opt --outdir=m5out/shaLarge configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/security/sha/sha' --input='configs/benchmarks/MiBench_ARM/security/sha/input_large.asc' --output='output_large.txt' --options=''

#Takes around 30min
fftLarge: makeDirfftLarge 
	build/ARM/gem5.opt --outdir=m5out/fftLarge configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/telecomm/FFT/fft' --input='' --output='' --options='8 32768'

#Takes around 1hour
crc32Large: makeDircrc32Large
	build/ARM/gem5.opt --outdir=m5out/crc32Large configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/telecomm/CRC32/crc' --input='configs/benchmarks/MiBench_ARM/telecomm/adpcm/data/large.pcm' --output='' --options=''

stringSearchLarge: makeDirstringSearch
	build/ARM/gem5.opt --outdir=m5out/stringSearch configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/office/stringsearch/search_large' --input='' --output='output_large.txt' --options=''

dijkstra: makeDirdijkstra
	build/ARM/gem5.opt --outdir=m5out/dijkstra configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/network/dijkstra/dijkstra_large' --input='configs/benchmarks/MiBench_ARM/network/dijkstra/input.dat' --output='output_large.dat' --options=''

rijndael: makeDirrijndael
	build/ARM/gem5.opt --outdir=m5out/rijndael configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/security/rijndael/rijndael' --input='configs/benchmarks/MiBench_ARM/security/rijndael/input_large.asc' --output='output_large.dec' --options=''

patricia: makeDirpatricia
	build/ARM/gem5.opt --outdir=m5out/patricia configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB'  --cmd='configs/benchmarks/MiBench_ARM/network/patricia/patricia' --input='configs/benchmarks/MiBench_ARM/network/patricia/large.udp' --output='output_large.txt' --options=''

bitcount: makeStatsDirBitcnts
	build/ARM/gem5.opt --outdir=m5out/Bitcnts configs/baseline/checkpointEveryxmillionInst.py --sys-clock='500MHz' --mem-size='128MB' --cpu-clock='500MHz' --l1d_size='16kB' --l1i_size='16kB' --l1d_assoc=4 --l1i_assoc=4 --l2cache --l2_size='4kB' --cmd='configs/benchmarks/MiBench_ARM/automotive/bitcount/bitcnts' --input='' --output='' --options='1125000'


makeDirdijkstra:
	mkdir -p m5out/dijkstra
	
makeDirstringSearch:
	mkdir -p m5out/stringSearch
makeDircrc32Large:
	mkdir -p m5out/crc32Large
	
makeDirfftLarge:
	mkdir -p m5out/fftLarge

makeDirshaLarge:
	mkdir -p m5out/shaLarge

makeDirlameLarge:
	mkdir -p m5out/lameLarge		

makeDirSusanSmoothing:
	mkdir -p m5out/susanSmoothing

makeStatsDirBasicmath_small:
	mkdir -p m5out/basicmath_small

makeStatsDirqsort_small:
	mkdir -p m5out/qsort_small

makeStatsDirqsort_large:
	mkdir -p m5out/qsort_large
	
makeStatsDirBasicmath_large:
	mkdir -p m5out/basicmath_large

makeDirrijndael:
	mkdir -p m5out/rijndael    

makeDirpatricia:
	mkdir -p m5out/patricia 

makeStatsDirBitcnts:
	mkdir -p m5out/bitcount    

clean:
	rm -f benchmarks

dirname:="l1Sensitivity/32kB_cache/4kB_STT"

#This command was made for copying the results of cache sensitivity
copy: makedir
	cp -r m5out/qsort_large m5out/basicmath_large m5out/bitcount m5out/susanSmoothing m5out/shaLarge m5out/fftLarge m5out/crc32Large m5out/stringSearch m5out/dijkstra results/$(dirname)

makedir:
	mkdir -p results/$(dirname) 
        
gemBuildARM:
	scons build/ARM/gem5.opt -j9 #instead of "ARM", you can replace it with any ISA from #build_opts

.PHONY: all clean
