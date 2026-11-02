import subprocess, time, urllib.request, json, base64, asyncio, aiohttp

chrome_path = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
proc = subprocess.Popen([
    chrome_path,
    "--headless=new",
    "--remote-debugging-port=9333",
    "--window-size=1920,1080",
    "--hide-scrollbars",
    "http://localhost:8000/tv-home/web/index.html?mock=1&alone=1&lang=pt"
])

try:
    time.sleep(2)
    tabs = json.loads(urllib.request.urlopen("http://127.0.0.1:9333/json").read())
    ws_url = tabs[0]["webSocketDebuggerUrl"]

    async def run():
        async with aiohttp.ClientSession() as session:
            async with session.ws_connect(ws_url) as ws:
                await asyncio.sleep(0.5)
                await ws.send_json({
                    "id": 1,
                    "method": "Runtime.evaluate",
                    "params": {"expression": "window.tv && window.tv.testExpand()"}
                })
                await ws.receive_json()
                await asyncio.sleep(0.8)
                await ws.send_json({
                    "id": 2,
                    "method": "Page.captureScreenshot",
                    "params": {"format": "png"}
                })
                while True:
                    msg = await ws.receive_json()
                    if msg.get("id") == 2:
                        data = base64.b64decode(msg["result"]["data"])
                        out_path = r"C:\Users\Trick\.gemini\antigravity\brain\8660abef-f9a6-4629-8eb2-83829ce5b728\panoramic_apps_drawer_preview.png"
                        with open(out_path, "wb") as f:
                            f.write(data)
                        print("Screenshot saved successfully:", out_path)
                        break

    asyncio.run(run())
finally:
    proc.terminate()
