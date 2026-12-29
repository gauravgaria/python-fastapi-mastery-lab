import asyncio


def recording_factories(events, names):
    def make(name):
        async def operation():
            events.append(f"start:{name}")
            await asyncio.sleep(0)
            events.append(f"end:{name}")
            return name.upper()

        return operation

    return [make(name) for name in names]


def test_greet(impl):
    assert asyncio.run(impl.greet("a")) == "hello a"
    assert impl.greet_sync("b") == "hello b"


def test_run_sequentially(impl):
    events = []
    result = asyncio.run(impl.run_sequentially(recording_factories(events, "ab")))
    assert result == ["A", "B"]
    assert events == ["start:a", "end:a", "start:b", "end:b"]


def test_run_concurrently(impl):
    events = []
    result = asyncio.run(impl.run_concurrently(recording_factories(events, "ab")))
    assert result == ["A", "B"]
    assert events == ["start:a", "start:b", "end:a", "end:b"]


def test_dashboard_fetches_overlap(impl):
    async def scenario():
        orders_started = asyncio.Event()

        async def fetch_user(user_id):
            await orders_started.wait()  # would deadlock if the calls were sequential
            return {"id": user_id}

        async def fetch_orders(user_id):
            orders_started.set()
            return [user_id * 10]

        async with asyncio.timeout(2):
            return await impl.load_dashboard(7, fetch_user, fetch_orders)

    assert asyncio.run(scenario()) == {"user": {"id": 7}, "orders": [70]}
