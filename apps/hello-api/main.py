import random, time
from fastapi import FastAPI, HTTPException

app = FastAPI()

@app.get("/health")
def health():
	return {"status": "ok"}

@app.get("/work")
def work(fail_rate: float = 0.0, delay_ms: int = 0):
	time.sleep( delay_ms / 1000 )
	if random.random() < fail_rate:
		raise HTTPException(status_code=500, detail="injected failure womp womp")
	return {"result": sum(range(100_000))}

