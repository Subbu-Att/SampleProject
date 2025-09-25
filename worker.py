import asyncio
from temporalio import worker
from counter.workflows import CounterWorkflow

async def main():
    worker_obj = worker.Worker(
        target=[CounterWorkflow],
        task_queue="counter-queue",
        address="localhost:7233",
    )
    print("Starting Counter worker…")
    await worker_obj.run()

if __name__ == "__main__":
    asyncio.run(main())
