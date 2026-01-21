import time
from fastapi import Request

#this middleware will measure the time taken to process each HTTP request
async def timer_middleware(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start_time
    response.headers["X-Process-Time"] = f"{duration:.2f}s"
    return response