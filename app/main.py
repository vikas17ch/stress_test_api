from fastapi import FastAPI
import asyncio

app = FastAPI()

# This global list simulates a memory leak by holding onto data indefinitely
memory_vault = []

@app.get("/")
async def root():
    return {"status": "Healthy", "message": "SRE Lab is Running"}

@app.get("/leak")
async def leak_memory():
    # This appends 10MB of data to the vault every time the endpoint is hit
    dump = "X" * (10 * 1024 * 1024) 
    memory_vault.append(dump)
    return {
        "status": "Memory Leaked!", 
        "current_leaks": len(memory_vault),
        "estimated_mb": len(memory_vault) * 10
    }