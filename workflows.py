from temporalio import workflow

@workflow.defn
class CounterWorkflow:
    def __init__(self):
        self.count = 0

    @workflow.run
    async def run(self) -> int:
        # initial run just returns when signaled or completed
        await workflow.wait_condition(lambda: False)  # keep workflow alive
        return self.count

    @workflow.signal
    def increment(self, value: int = 1) -> None:
        self.count += value

    @workflow.query
    def get_count(self) -> int:
        return self.count
