import re,glob
p=glob.glob('/input/*')[0]
open('/output/'+p[7:-3]+'.out','w').write(str(sum(map(int,re.findall(r'took=(\d+)ms',open(p).read())))))