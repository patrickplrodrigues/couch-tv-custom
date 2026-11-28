import sys
sys.path.insert(0, "tv-home/tools")
import tvadb

tv = tvadb.connect()
out = tv.shell("dumpsys activity activities")
for line in out.splitlines():
    if "topResumedActivity" in line or "mResumedActivity" in line:
        print(line)
