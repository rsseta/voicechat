from aiohttp import web

clients = []

async def ws_handler(request):
    ws = web.WebSocketResponse()
    await ws.prepare(request)

    clients.append(ws)

    async for msg in ws:
        for c in clients:
            if c != ws:
                await c.send_str(msg.data)

    clients.remove(ws)
    return ws

# 🔥 HTML SERVİS ET
async def index(request):
    return web.FileResponse("index.html")

app = web.Application()
app.router.add_get("/", index)
app.router.add_get("/ws", ws_handler)

web.run_app(app, port=8080)