import sys
sys.path.insert(0, 'tv-home/tools')
import tvadb, time, re

tv = tvadb.connect()
tv.shell('uiautomator dump /sdcard/dump.xml')
time.sleep(1.0)
xml = tv.shell('cat /sdcard/dump.xml')
items = re.findall(r'text="([^"]+)"', xml)
print("Visible items:", items)
