import pytest
from fastapi.testclient import TestClient


@pytest.fixture
def path(tmp_path):
    return tmp_path / "jobs.db"


@pytest.fixture
def queue(impl, path):
    return impl.SqliteJobQueue(path, max_attempts=2)


def test_background_task_runs_in_process(impl, queue):
    sent = []
    client = TestClient(impl.create_app(sent.append, queue))
    response = client.post("/signups/background", json={"email": "a@example.com"})
    assert (response.status_code, response.json()) == (202, {"mode": "in-process"})
    assert sent == ["a@example.com"]
    assert queue.claim() is None


def test_background_failure_is_lost(impl, queue):
    def broken(email):
        raise ConnectionError("mail server down")

    client = TestClient(impl.create_app(broken, queue), raise_server_exceptions=False)
    response = client.post("/signups/background", json={"email": "a@example.com"})
    assert response.status_code == 202  # the caller was told it was accepted
    assert queue.claim() is None  # and nothing remains to retry


def test_queued_signup_survives_a_restart(impl, queue, path):
    sent = []
    client = TestClient(impl.create_app(sent.append, queue))
    response = client.post("/signups/queued", json={"email": "a@example.com"})
    assert (response.status_code, response.json()) == (202, {"job_id": 1})
    assert sent == []

    restarted = impl.SqliteJobQueue(path)
    assert impl.run_worker(restarted, sent.append) == 1
    assert sent == ["a@example.com"]
    assert restarted.status(1) == "done"


def test_claim_is_exclusive_and_ordered(queue):
    queue.enqueue("first")
    queue.enqueue("second")
    first, second = queue.claim(), queue.claim()
    assert (first.payload, first.attempts, second.payload) == ("first", 1, "second")
    assert queue.claim() is None


def test_failures_retry_then_die(impl, queue):
    bad, good = queue.enqueue("bad"), queue.enqueue("good")
    seen = []

    def handler(payload):
        seen.append(payload)
        if payload == "bad":
            raise ValueError(payload)

    assert impl.run_worker(queue, handler) == 1
    assert seen == ["bad", "bad", "good"]
    assert (queue.status(bad), queue.status(good)) == ("dead", "done")


def test_recover_returns_abandoned_jobs(queue):
    job_id = queue.enqueue("x")
    queue.claim()  # the worker "crashes" here
    assert queue.status(job_id) == "processing"
    assert queue.recover() == 1
    assert queue.claim().attempts == 2
