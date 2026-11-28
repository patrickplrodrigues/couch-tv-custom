import base64
import os
import sys

sys.path.insert(0, os.path.abspath('tv-home/tools'))
os.environ['TV_IP'] = '192.168.1.69'
import tvadb

tv = tvadb.connect()
# Take fresh screenshot
tv.shell('screencap -p /sdcard/tv_shot.png')
raw = tv.shell('base64 /sdcard/tv_shot.png')

lines = raw.strip().split('\n')
clean_b64 = ''.join([l.strip() for l in lines if not l.startswith('Init') and not l.startswith('open')])
data = base64.b64decode(clean_b64)
out_path = r'C:\Users\Trick\.gemini\antigravity\brain\8660abef-f9a6-4629-8eb2-83829ce5b728\tv_live_screenshot.png'
with open(out_path, 'wb') as f:
    f.write(data)
print('Live TV screenshot downloaded successfully! Size:', len(data))
