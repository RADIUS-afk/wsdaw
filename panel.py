#!/usr/bin/env python3
import json, uuid, aiohttp, aiohttp.web as web
from flooder import start_job, stop_job

routes = web.RouteTableDef()

@routes.get("/")
async def index(req):
    raise web.HTTPFound("/static/index.html")

@routes.post("/api/start")
async def start(req):
    body = await req.json()
    job_id = str(uuid.uuid4())[:8]
    await start_job(
        job_id,
        body["mode"],      # udp | tcp | http
        body["target"],
        int(body["port"]),
        int(body["duration"])
    )
    return web.json_response({"job_id": job_id})

@routes.post("/api/stop")
async def stop(req):
    body = await req.json()
    stop_job(body["job_id"])
    return web.json_response({"status": "ok"})

app = web.Application()
app.add_routes(routes)
app.router.add_static("/static", path="static", name="static")

if __name__ == "__main__":
    web.run_app(app, host="127.0.0.1", port=8080)