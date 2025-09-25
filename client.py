import asyncio
from temporalio.client import Client
from counter.workflows import CounterWorkflow

async def main():
    client = await Client.connect("localhost:7233")
    # 1) Start the workflow
    handle = await client.start_workflow(
        CounterWorkflow.run,
        id="counter-001",
        task_queue="counter-queue",
    )
    # 2) Send some increment signals
    await handle.signal(CounterWorkflow.increment, 5)
    await handle.signal(CounterWorkflow.increment, 3)
    # 3) Query the current count
    current = await handle.query(CounterWorkflow.get_count)
    print(f"Current count is {current}")  # => 8
    # 4) Optionally, cancel or let it complete
    await handle.cancel()

if __name__ == "__main__":
    asyncio.run(main())
