# Curriculum crosswalk

Maps the theory curriculum to practical exercises.

**Precision of the mapping.** Theory days and topic ID ranges are mapped per module. The
repository does not contain the theory topic titles, so individual exercises are not assigned
to individual topic IDs.

| Theory | Topic IDs | Module |
| --- | --- | --- |
| Day 1 | 1.1–1.8b | [P01: Python Fundamentals and Collections](#p01) |
| Day 2 | 2.1–2.6 | [P02: Functions, OOP and Decorators](#p02) |
| Day 3 | 3.1–3.5 | [P03: Generators and Resource Management](#p03) |
| Days 4–5 | 4.1–4.6 and 5.1–5.6 | [P04: Concurrency, AsyncIO and HTTP Clients](#p04) |
| Day 6 | 6.1–6.5 | [P05: FastAPI and Pydantic](#p05) |
| Day 7 | 7.1–7.5 | [P06: Dependency Injection and Application Lifecycle](#p06) |
| Day 8 | 8.1–8.5 | [P07: SQLAlchemy and PostgreSQL](#p07) |
| Days 9–10 | 9.1–9.6 and 10.1–10.6 | [P08: Testing, Security and Production AI Backend](#p08) |

## P01

Python Fundamentals and Collections. Day 1, topics 1.1–1.8b.

| Exercise | Concepts | Source files | Tests | Limitations |
| --- | --- | --- | --- | --- |
| P01.01 | variables, f-strings, indexing, slicing, conditions, loops, list comprehensions | [question](../../labs/questions/p01_python_fundamentals/p01_01_syntax_basics.py), [solution](../../labs/solutions/p01_python_fundamentals/p01_01_syntax_basics.py) | [portable](../../tests/labs/p01/test_p01_01_syntax_basics.py) | — |
| P01.02 | source to bytecode compilation, dis, object references, id(), is versus == | [question](../../labs/questions/p01_python_fundamentals/p01_02_execution_and_identity.py), [solution](../../labs/solutions/p01_python_fundamentals/p01_02_execution_and_identity.py) | [portable](../../tests/labs/p01/test_p01_02_execution_and_identity.py) | Opcode names are CPython implementation details and vary between versions. |
| P01.03 | mutable vs immutable, shallow and deep copy, call by sharing, mutable defaults | [question](../../labs/questions/p01_python_fundamentals/p01_03_mutability_and_copies.py), [solution](../../labs/solutions/p01_python_fundamentals/p01_03_mutability_and_copies.py) | [portable](../../tests/labs/p01/test_p01_03_mutability_and_copies.py) | — |
| P01.04 | list, tuple, dict, set, frozenset, set algebra, sorting, grouping | [question](../../labs/questions/p01_python_fundamentals/p01_04_collections.py), [solution](../../labs/solutions/p01_python_fundamentals/p01_04_collections.py) | [portable](../../tests/labs/p01/test_p01_04_collections.py) | — |
| P01.05 | __hash__, __eq__, dict keys, hash collisions, collection choice, Big-O | [question](../../labs/questions/p01_python_fundamentals/p01_05_hashability.py), [solution](../../labs/solutions/p01_python_fundamentals/p01_05_hashability.py) | [portable](../../tests/labs/p01/test_p01_05_hashability.py) | — |

## P02

Functions, OOP and Decorators. Day 2, topics 2.1–2.6.

| Exercise | Concepts | Source files | Tests | Limitations |
| --- | --- | --- | --- | --- |
| P02.01 | defaults, *args, **kwargs, keyword-only arguments, lambda, unpacking | [question](../../labs/questions/p02_functions_oop_decorators/p02_01_function_arguments.py), [solution](../../labs/solutions/p02_functions_oop_decorators/p02_01_function_arguments.py) | [portable](../../tests/labs/p02/test_p02_01_function_arguments.py) | — |
| P02.02 | __init__, instance vs class attributes, classmethod, staticmethod, properties | [question](../../labs/questions/p02_functions_oop_decorators/p02_02_classes.py), [solution](../../labs/solutions/p02_functions_oop_decorators/p02_02_classes.py) | [portable](../../tests/labs/p02/test_p02_02_classes.py) | — |
| P02.03 | polymorphism, super(), method resolution order, abc.ABC, typing.Protocol | [question](../../labs/questions/p02_functions_oop_decorators/p02_03_inheritance_and_protocols.py), [solution](../../labs/solutions/p02_functions_oop_decorators/p02_03_inheritance_and_protocols.py) | [portable](../../tests/labs/p02/test_p02_03_inheritance_and_protocols.py) | — |
| P02.04 | LEGB lookup, closures, nonlocal, global, late binding | [question](../../labs/questions/p02_functions_oop_decorators/p02_04_scope_and_closures.py), [solution](../../labs/solutions/p02_functions_oop_decorators/p02_04_scope_and_closures.py) | [portable](../../tests/labs/p02/test_p02_04_scope_and_closures.py) | — |
| P02.05 | higher-order functions, decorator factories, functools.wraps, logging, timing | [question](../../labs/questions/p02_functions_oop_decorators/p02_05_decorators.py), [solution](../../labs/solutions/p02_functions_oop_decorators/p02_05_decorators.py) | [portable](../../tests/labs/p02/test_p02_05_decorators.py) | — |

## P03

Generators and Resource Management. Day 3, topics 3.1–3.5.

| Exercise | Concepts | Source files | Tests | Limitations |
| --- | --- | --- | --- | --- |
| P03.01 | __iter__, __next__, StopIteration, iterable vs iterator, lazy pagination | [question](../../labs/questions/p03_generators_resources/p03_01_iterators.py), [solution](../../labs/solutions/p03_generators_resources/p03_01_iterators.py) | [portable](../../tests/labs/p03/test_p03_01_iterators.py) | — |
| P03.02 | yield, lazy evaluation, generator expressions, pipelines | [question](../../labs/questions/p03_generators_resources/p03_02_generators.py), [solution](../../labs/solutions/p03_generators_resources/p03_02_generators.py) | [portable](../../tests/labs/p03/test_p03_02_generators.py) | — |
| P03.03 | __enter__, __exit__, contextlib.contextmanager, exception suppression | [question](../../labs/questions/p03_generators_resources/p03_03_context_managers.py), [solution](../../labs/solutions/p03_generators_resources/p03_03_context_managers.py) | [portable](../../tests/labs/p03/test_p03_03_context_managers.py) | — |
| P03.04 | pathlib, streaming reads, custom exceptions, raise from, try/finally, atomic write | [question](../../labs/questions/p03_generators_resources/p03_04_files_and_errors.py), [solution](../../labs/solutions/p03_generators_resources/p03_04_files_and_errors.py) | [portable](../../tests/labs/p03/test_p03_04_files_and_errors.py) | — |

## P04

Concurrency, AsyncIO and HTTP Clients. Days 4–5, topics 4.1–4.6 and 5.1–5.6.

| Exercise | Concepts | Source files | Tests | Limitations |
| --- | --- | --- | --- | --- |
| P04.01 | sys.getrefcount, weakref, gc, reference cycles, GIL observation | [question](../../labs/questions/p04_concurrency_asyncio/p04_01_refcounting_gc_gil.py), [solution](../../labs/solutions/p04_concurrency_asyncio/p04_01_refcounting_gc_gil.py) | [portable](../../tests/labs/p04/test_p04_01_refcounting_gc_gil.py) | Observation only. Behaviour is specific to CPython; the GIL cannot be measured reliably. |
| P04.02 | ThreadPoolExecutor, ProcessPoolExecutor, concurrency vs parallelism, pickling | [question](../../labs/questions/p04_concurrency_asyncio/p04_02_threads_and_processes.py), [solution](../../labs/solutions/p04_concurrency_asyncio/p04_02_threads_and_processes.py) | [portable](../../tests/labs/p04/test_p04_02_threads_and_processes.py) | — |
| P04.03 | shared state, lost update, check-then-act, threading.Lock, threading.Barrier | [question](../../labs/questions/p04_concurrency_asyncio/p04_03_thread_safety.py), [solution](../../labs/solutions/p04_concurrency_asyncio/p04_03_thread_safety.py) | [portable](../../tests/labs/p04/test_p04_03_thread_safety.py) | — |
| P04.04 | async def, await, asyncio.run, create_task, sequential vs concurrent execution | [question](../../labs/questions/p04_concurrency_asyncio/p04_04_coroutines.py), [solution](../../labs/solutions/p04_concurrency_asyncio/p04_04_coroutines.py) | [portable](../../tests/labs/p04/test_p04_04_coroutines.py) | — |
| P04.05 | asyncio.gather, TaskGroup, ExceptionGroup, Semaphore, background task references | [question](../../labs/questions/p04_concurrency_asyncio/p04_05_structured_concurrency.py), [solution](../../labs/solutions/p04_concurrency_asyncio/p04_05_structured_concurrency.py) | [portable](../../tests/labs/p04/test_p04_05_structured_concurrency.py) | — |
| P04.06 | httpx.AsyncClient, pooling, timeouts, bounded retry, deadlines, cancellation, to_thread | [question](../../labs/questions/p04_concurrency_asyncio/p04_06_resilient_http_client.py), [solution](../../labs/solutions/p04_concurrency_asyncio/p04_06_resilient_http_client.py) | [portable](../../tests/labs/p04/test_p04_06_resilient_http_client.py) | — |

## P05

FastAPI and Pydantic. Day 6, topics 6.1–6.5.

| Exercise | Concepts | Source files | Tests | Limitations |
| --- | --- | --- | --- | --- |
| P05.01 | WSGI callable, ASGI scope/receive/send, Starlette, FastAPI, uvicorn.Config | [question](../../labs/questions/p05_fastapi_pydantic/p05_01_asgi_and_wsgi.py), [solution](../../labs/solutions/p05_fastapi_pydantic/p05_01_asgi_and_wsgi.py) | [portable](../../tests/labs/p05/test_p05_01_asgi_and_wsgi.py) | — |
| P05.02 | APIRouter, path operations, status codes, HTTPException, OpenAPI and Swagger | [question](../../labs/questions/p05_fastapi_pydantic/p05_02_ticket_crud.py), [solution](../../labs/solutions/p05_fastapi_pydantic/p05_02_ticket_crud.py) | [portable](../../tests/labs/p05/test_p05_02_ticket_crud.py) | — |
| P05.03 | threadpool execution, event loop, run_in_threadpool, concurrent awaits | [question](../../labs/questions/p05_fastapi_pydantic/p05_03_sync_and_async_endpoints.py), [solution](../../labs/solutions/p05_fastapi_pydantic/p05_03_sync_and_async_endpoints.py) | [portable](../../tests/labs/p05/test_p05_03_sync_and_async_endpoints.py) | — |
| P05.04 | BaseModel, Field, field_validator, model_validator, SecretStr, from_attributes, 422 | [question](../../labs/questions/p05_fastapi_pydantic/p05_04_pydantic_schemas.py), [solution](../../labs/solutions/p05_fastapi_pydantic/p05_04_pydantic_schemas.py) | [portable](../../tests/labs/p05/test_p05_04_pydantic_schemas.py) | — |

## P06

Dependency Injection and Application Lifecycle. Day 7, topics 7.1–7.5.

| Exercise | Concepts | Source files | Tests | Limitations |
| --- | --- | --- | --- | --- |
| P06.01 | Depends, sub-dependencies, per-request caching, yield dependencies, cleanup | [question](../../labs/questions/p06_dependency_injection/p06_01_dependency_injection.py), [solution](../../labs/solutions/p06_dependency_injection/p06_01_dependency_injection.py) | [portable](../../tests/labs/p06/test_p06_01_dependency_injection.py) | — |
| P06.02 | lifespan context manager, startup order, shutdown order, partial failure | [question](../../labs/questions/p06_dependency_injection/p06_02_lifespan.py), [solution](../../labs/solutions/p06_dependency_injection/p06_02_lifespan.py) | [portable](../../tests/labs/p06/test_p06_02_lifespan.py) | — |
| P06.03 | BaseHTTPMiddleware, call_next, registration order, contextvars, request headers | [question](../../labs/questions/p06_dependency_injection/p06_03_middleware.py), [solution](../../labs/solutions/p06_dependency_injection/p06_03_middleware.py) | [portable](../../tests/labs/p06/test_p06_03_middleware.py) | — |
| P06.04 | exception handlers, error envelope, logging, environment configuration, fail fast | [question](../../labs/questions/p06_dependency_injection/p06_04_errors_logging_config.py), [solution](../../labs/solutions/p06_dependency_injection/p06_04_errors_logging_config.py) | [portable](../../tests/labs/p06/test_p06_04_errors_logging_config.py) | — |

## P07

SQLAlchemy and PostgreSQL. Day 8, topics 8.1–8.5.

| Exercise | Concepts | Source files | Tests | Limitations |
| --- | --- | --- | --- | --- |
| P07.01 | DeclarativeBase, Mapped, mapped_column, relationship, Engine, pool, sessionmaker | [question](../../labs/questions/p07_sqlalchemy_postgresql/p07_01_orm_engine_sessions.py), [solution](../../labs/solutions/p07_sqlalchemy_postgresql/p07_01_orm_engine_sessions.py) | [portable](../../tests/labs/p07/test_p07_01_orm_engine_sessions.py), [PostgreSQL](../../tests/labs/p07/test_p07_01_orm_engine_sessions_postgres.py) | — |
| P07.02 | AsyncSession, session.begin, flush, commit, rollback, atomic transfer | [question](../../labs/questions/p07_sqlalchemy_postgresql/p07_02_crud_and_transactions.py), [solution](../../labs/solutions/p07_sqlalchemy_postgresql/p07_02_crud_and_transactions.py) | [portable](../../tests/labs/p07/test_p07_02_crud_and_transactions.py), [PostgreSQL](../../tests/labs/p07/test_p07_02_crud_and_transactions_postgres.py) | — |
| P07.03 | lost update, optimistic version check, SELECT FOR UPDATE, isolation levels | [question](../../labs/questions/p07_sqlalchemy_postgresql/p07_03_isolation_and_concurrency.py), [solution](../../labs/solutions/p07_sqlalchemy_postgresql/p07_03_isolation_and_concurrency.py) | [portable](../../tests/labs/p07/test_p07_03_isolation_and_concurrency.py), [PostgreSQL](../../tests/labs/p07/test_p07_03_isolation_and_concurrency_postgres.py) | Isolation behaviour is only verified in the PostgreSQL lane; SQLite ignores FOR UPDATE. |
| P07.04 | lazy loading, selectinload, joinedload, Index, offset and keyset pagination | [question](../../labs/questions/p07_sqlalchemy_postgresql/p07_04_query_performance.py), [solution](../../labs/solutions/p07_sqlalchemy_postgresql/p07_04_query_performance.py) | [portable](../../tests/labs/p07/test_p07_04_query_performance.py), [PostgreSQL](../../tests/labs/p07/test_p07_04_query_performance_postgres.py) | — |
| P07.05 | repository, service, request-scoped session, transaction boundary, error mapping | [question](../../labs/questions/p07_sqlalchemy_postgresql/p07_05_fastapi_repository_service.py), [solution](../../labs/solutions/p07_sqlalchemy_postgresql/p07_05_fastapi_repository_service.py) | [portable](../../tests/labs/p07/test_p07_05_fastapi_repository_service.py), [PostgreSQL](../../tests/labs/p07/test_p07_05_fastapi_repository_service_postgres.py) | — |

## P08

Testing, Security and Production AI Backend. Days 9–10, topics 9.1–9.6 and 10.1–10.6.

| Exercise | Concepts | Source files | Tests | Limitations |
| --- | --- | --- | --- | --- |
| P08.01 | password hashing, JWT claims, OAuth2PasswordBearer, roles, tenant scoping, validation | [question](../../labs/questions/p08_production_ai_backend/p08_01_auth_rbac_tenancy.py), [solution](../../labs/solutions/p08_production_ai_backend/p08_01_auth_rbac_tenancy.py) | [portable](../../tests/labs/p08/test_p08_01_auth_rbac_tenancy.py) | Teaching model only. Production systems should use an identity provider. |
| P08.02 | create_autospec, AsyncMock, dependency_overrides, TestClient, AsyncClient, parametrize | [question](../../labs/questions/p08_production_ai_backend/p08_02_testing_techniques.py), [solution](../../labs/solutions/p08_production_ai_backend/p08_02_testing_techniques.py) | [portable](../../tests/labs/p08/test_p08_02_testing_techniques.py) | — |
| P08.03 | idempotency key, request fingerprint, replay, 201 and Location, 400, 404, 422 | [question](../../labs/questions/p08_production_ai_backend/p08_03_idempotency.py), [solution](../../labs/solutions/p08_production_ai_backend/p08_03_idempotency.py) | [portable](../../tests/labs/p08/test_p08_03_idempotency.py) | The store is in memory and protects a single process only. |
| P08.04 | worker processes, per-process state, connection budgets, uvicorn.Config | [question](../../labs/questions/p08_production_ai_backend/p08_04_workers_and_scaling.py), [solution](../../labs/solutions/p08_production_ai_backend/p08_04_workers_and_scaling.py) | [portable](../../tests/labs/p08/test_p08_04_workers_and_scaling.py) | Sizing formulas are starting points; real values come from load testing. |
| P08.05 | BackgroundTasks, job persistence, claim/ack/retry, dead jobs, at-least-once delivery | [question](../../labs/questions/p08_production_ai_backend/p08_05_background_and_queues.py), [solution](../../labs/solutions/p08_production_ai_backend/p08_05_background_and_queues.py) | [portable](../../tests/labs/p08/test_p08_05_background_and_queues.py) | The SQLite queue is a demonstration, not a broker; it has no leases or heartbeats. |
| P08.06 | TTL cache, token bucket, load shedding, liveness, readiness, JSON logging | [question](../../labs/questions/p08_production_ai_backend/p08_06_resilience_and_observability.py), [solution](../../labs/solutions/p08_production_ai_backend/p08_06_resilience_and_observability.py) | [portable](../../tests/labs/p08/test_p08_06_resilience_and_observability.py) | Cache and limiters are per process; no metrics or tracing backend is used. |
| P08.07 | provider interface, structured output, fallback, timeout, SSE, evaluation, redaction, cost | [question](../../labs/questions/p08_production_ai_backend/p08_07_llm_backend.py), [solution](../../labs/solutions/p08_production_ai_backend/p08_07_llm_backend.py) | [portable](../../tests/labs/p08/test_p08_07_llm_backend.py) | The provider is simulated. Redaction and delimiting reduce, but do not remove, risk. |

## Limitations that apply across modules

- External services (HTTP, model provider, email) are simulated. Nothing is billed and no
  network access is needed by the tests.
- PostgreSQL-specific behaviour is verified only by the `*_postgres.py` tests. A passing SQLite
  test is not evidence of PostgreSQL locking or isolation behaviour.
- Concurrency tests use barriers, events and injected pauses rather than timing thresholds.
  An incorrect lock implementation is very likely, but not mathematically certain, to fail.
- Caches, rate limiters, idempotency records and queues are single-node teaching models.
