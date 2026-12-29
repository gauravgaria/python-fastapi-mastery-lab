import pytest


@pytest.mark.parametrize(
    ("cpus", "memory", "per_worker", "expected"),
    [(2, 4096, 200, 5), (8, 1024, 300, 3), (4, 100, 500, 1)],
)
def test_recommended_workers(impl, cpus, memory, per_worker, expected):
    assert impl.recommended_workers(cpus, memory, per_worker) == expected


@pytest.mark.parametrize("args", [(0, 1, 1), (1, 0, 1), (1, 1, 0)])
def test_recommended_workers_validation(impl, args):
    with pytest.raises(ValueError):
        impl.recommended_workers(*args)


def test_connection_budget(impl):
    assert impl.total_db_connections(3, 4, 5, 10) == 180
    assert impl.pool_size_per_worker(100, 10, 3, 4) == 7
    with pytest.raises(ValueError):
        impl.pool_size_per_worker(20, 10, 4, 4)


def test_processes_do_not_share_memory(impl):
    children, parent = impl.isolated_increments(processes=2, increments=5)
    assert children == [5, 5]
    assert parent == 0


def test_server_config(impl):
    config = impl.server_config("service.main:app", 4)
    assert (config.host, config.port, config.workers) == ("0.0.0.0", 8000, 4)
    assert config.proxy_headers is False
    assert impl.server_config(object(), 1).workers == 1
    for app, workers in [(object(), 2), ("service.main:app", 0)]:
        with pytest.raises(ValueError):
            impl.server_config(app, workers)
