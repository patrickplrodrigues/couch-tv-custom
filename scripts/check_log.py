import sys
sys.path.insert(0, 'tv-home/tools')
import tvadb

tv = tvadb.connect()
out = tv.shell('logcat -d -t 150')
for line in out.splitlines():
    lower = line.lower()
    if any(k in lower for k in ['flar2', 'keycode', 'buttonmapper', 'keyevent', 'interceptkey']):
        print(line)
