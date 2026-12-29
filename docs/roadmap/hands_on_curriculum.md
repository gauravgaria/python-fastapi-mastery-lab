# Hands-on curriculum

Eight practical modules with 40 exercise groups. The existing theory curriculum is unchanged;
this is its practical companion. [Coding problems](../../coding_problems/README.md) are a
separate track.

Each exercise has a question file (you implement it), a reference solution and tests. Work
through [the workflow in the README](../../README.md#how-to-work-through-an-exercise).

## Recommended order

Follow the modules in order, P01 to P08, and the exercises in numeric order. No exercise
depends on a later one. Do one or two coding problems a day alongside.

| Module | Title | Theory | Exercises | Estimated time |
| --- | --- | --- | --- | --- |
| P01 | Python Fundamentals and Collections | Day 1 | 5 | 75 min |
| P02 | Functions, OOP and Decorators | Day 2 | 5 | 90 min |
| P03 | Generators and Resource Management | Day 3 | 4 | 75 min |
| P04 | Concurrency, AsyncIO and HTTP Clients | Days 4–5 | 6 | 120 min |
| P05 | FastAPI and Pydantic | Day 6 | 4 | 90 min |
| P06 | Dependency Injection and Application Lifecycle | Day 7 | 4 | 90 min |
| P07 | SQLAlchemy and PostgreSQL | Day 8 | 5 | 120 min |
| P08 | Testing, Security and Production AI Backend | Days 9–10 | 7 | 150 min |
| **Total** | | | **40** | **810 min (13.5 h)** |

Times are estimates for implementing a question, not for reading the theory.

## P01: Python Fundamentals and Collections

**Objective:** Read and write idiomatic Python and reason about objects, mutability and collections.

**Theory:** Day 1, topics 1.1–1.8b. **Estimated time:** 75 minutes.

### P01.01: Syntax, strings, slicing, loops and comprehensions

- Objective: Write everyday Python syntax without translating from Java.
- Level: Beginner, 15 minutes
- Prerequisites: None
- Question: [labs/questions/p01_python_fundamentals/p01_01_syntax_basics.py](../../labs/questions/p01_python_fundamentals/p01_01_syntax_basics.py)
- Solution: [labs/solutions/p01_python_fundamentals/p01_01_syntax_basics.py](../../labs/solutions/p01_python_fundamentals/p01_01_syntax_basics.py)
- Tests: [tests/labs/p01/test_p01_01_syntax_basics.py](../../tests/labs/p01/test_p01_01_syntax_basics.py)
- Run: `uv run pytest tests/labs/p01/test_p01_01_syntax_basics.py --target=questions -v`

### P01.02: Execution model, bytecode, references and identity

- Objective: Explain how CPython executes code and tell identity apart from equality.
- Level: Beginner, 15 minutes
- Prerequisites: P01.01
- Question: [labs/questions/p01_python_fundamentals/p01_02_execution_and_identity.py](../../labs/questions/p01_python_fundamentals/p01_02_execution_and_identity.py)
- Solution: [labs/solutions/p01_python_fundamentals/p01_02_execution_and_identity.py](../../labs/solutions/p01_python_fundamentals/p01_02_execution_and_identity.py)
- Tests: [tests/labs/p01/test_p01_02_execution_and_identity.py](../../tests/labs/p01/test_p01_02_execution_and_identity.py)
- Run: `uv run pytest tests/labs/p01/test_p01_02_execution_and_identity.py --target=questions -v`

### P01.03: Mutability, copying and argument passing

- Objective: Predict when a change is visible to the caller and copy data deliberately.
- Level: Intermediate, 15 minutes
- Prerequisites: P01.02
- Question: [labs/questions/p01_python_fundamentals/p01_03_mutability_and_copies.py](../../labs/questions/p01_python_fundamentals/p01_03_mutability_and_copies.py)
- Solution: [labs/solutions/p01_python_fundamentals/p01_03_mutability_and_copies.py](../../labs/solutions/p01_python_fundamentals/p01_03_mutability_and_copies.py)
- Tests: [tests/labs/p01/test_p01_03_mutability_and_copies.py](../../tests/labs/p01/test_p01_03_mutability_and_copies.py)
- Run: `uv run pytest tests/labs/p01/test_p01_03_mutability_and_copies.py --target=questions -v`

### P01.04: Lists, tuples, dicts, sets and frozensets

- Objective: Pick and use the right built-in collection for common backend data shaping.
- Level: Beginner, 15 minutes
- Prerequisites: P01.01
- Question: [labs/questions/p01_python_fundamentals/p01_04_collections.py](../../labs/questions/p01_python_fundamentals/p01_04_collections.py)
- Solution: [labs/solutions/p01_python_fundamentals/p01_04_collections.py](../../labs/solutions/p01_python_fundamentals/p01_04_collections.py)
- Tests: [tests/labs/p01/test_p01_04_collections.py](../../tests/labs/p01/test_p01_04_collections.py)
- Run: `uv run pytest tests/labs/p01/test_p01_04_collections.py --target=questions -v`

### P01.05: Hashability, custom keys, collisions and complexity

- Objective: Write correct value objects for dict keys and choose O(1) lookups.
- Level: Intermediate, 15 minutes
- Prerequisites: P01.04
- Question: [labs/questions/p01_python_fundamentals/p01_05_hashability.py](../../labs/questions/p01_python_fundamentals/p01_05_hashability.py)
- Solution: [labs/solutions/p01_python_fundamentals/p01_05_hashability.py](../../labs/solutions/p01_python_fundamentals/p01_05_hashability.py)
- Tests: [tests/labs/p01/test_p01_05_hashability.py](../../tests/labs/p01/test_p01_05_hashability.py)
- Run: `uv run pytest tests/labs/p01/test_p01_05_hashability.py --target=questions -v`

## P02: Functions, OOP and Decorators

**Objective:** Use Python's function, class and decorator model confidently.

**Theory:** Day 2, topics 2.1–2.6. **Estimated time:** 90 minutes.

### P02.01: Arguments, lambdas, packing and unpacking

- Objective: Design and call flexible Python function signatures.
- Level: Beginner, 15 minutes
- Prerequisites: P01
- Question: [labs/questions/p02_functions_oop_decorators/p02_01_function_arguments.py](../../labs/questions/p02_functions_oop_decorators/p02_01_function_arguments.py)
- Solution: [labs/solutions/p02_functions_oop_decorators/p02_01_function_arguments.py](../../labs/solutions/p02_functions_oop_decorators/p02_01_function_arguments.py)
- Tests: [tests/labs/p02/test_p02_01_function_arguments.py](../../tests/labs/p02/test_p02_01_function_arguments.py)
- Run: `uv run pytest tests/labs/p02/test_p02_01_function_arguments.py --target=questions -v`

### P02.02: Classes, attributes, class methods and static methods

- Objective: Model state and behaviour with idiomatic Python classes.
- Level: Beginner, 20 minutes
- Prerequisites: P02.01
- Question: [labs/questions/p02_functions_oop_decorators/p02_02_classes.py](../../labs/questions/p02_functions_oop_decorators/p02_02_classes.py)
- Solution: [labs/solutions/p02_functions_oop_decorators/p02_02_classes.py](../../labs/solutions/p02_functions_oop_decorators/p02_02_classes.py)
- Tests: [tests/labs/p02/test_p02_02_classes.py](../../tests/labs/p02/test_p02_02_classes.py)
- Run: `uv run pytest tests/labs/p02/test_p02_02_classes.py --target=questions -v`

### P02.03: Inheritance, super(), MRO, ABCs and Protocol

- Objective: Choose between nominal (ABC) and structural (Protocol) typing.
- Level: Intermediate, 20 minutes
- Prerequisites: P02.02
- Question: [labs/questions/p02_functions_oop_decorators/p02_03_inheritance_and_protocols.py](../../labs/questions/p02_functions_oop_decorators/p02_03_inheritance_and_protocols.py)
- Solution: [labs/solutions/p02_functions_oop_decorators/p02_03_inheritance_and_protocols.py](../../labs/solutions/p02_functions_oop_decorators/p02_03_inheritance_and_protocols.py)
- Tests: [tests/labs/p02/test_p02_03_inheritance_and_protocols.py](../../tests/labs/p02/test_p02_03_inheritance_and_protocols.py)
- Run: `uv run pytest tests/labs/p02/test_p02_03_inheritance_and_protocols.py --target=questions -v`

### P02.04: LEGB scope, closures, global and nonlocal

- Objective: Know which variable a name refers to and keep state in closures.
- Level: Intermediate, 15 minutes
- Prerequisites: P02.01
- Question: [labs/questions/p02_functions_oop_decorators/p02_04_scope_and_closures.py](../../labs/questions/p02_functions_oop_decorators/p02_04_scope_and_closures.py)
- Solution: [labs/solutions/p02_functions_oop_decorators/p02_04_scope_and_closures.py](../../labs/solutions/p02_functions_oop_decorators/p02_04_scope_and_closures.py)
- Tests: [tests/labs/p02/test_p02_04_scope_and_closures.py](../../tests/labs/p02/test_p02_04_scope_and_closures.py)
- Run: `uv run pytest tests/labs/p02/test_p02_04_scope_and_closures.py --target=questions -v`

### P02.05: Decorators, functools.wraps, logging and timing

- Objective: Write decorators that preserve the wrapped function's identity and behaviour.
- Level: Intermediate, 20 minutes
- Prerequisites: P02.04
- Question: [labs/questions/p02_functions_oop_decorators/p02_05_decorators.py](../../labs/questions/p02_functions_oop_decorators/p02_05_decorators.py)
- Solution: [labs/solutions/p02_functions_oop_decorators/p02_05_decorators.py](../../labs/solutions/p02_functions_oop_decorators/p02_05_decorators.py)
- Tests: [tests/labs/p02/test_p02_05_decorators.py](../../tests/labs/p02/test_p02_05_decorators.py)
- Run: `uv run pytest tests/labs/p02/test_p02_05_decorators.py --target=questions -v`

## P03: Generators and Resource Management

**Objective:** Process data lazily and release resources reliably.

**Theory:** Day 3, topics 3.1–3.5. **Estimated time:** 75 minutes.

### P03.01: Iterables and iterators

- Objective: Implement the iteration protocol by hand and explain what a for loop does.
- Level: Beginner, 15 minutes
- Prerequisites: P02.02
- Question: [labs/questions/p03_generators_resources/p03_01_iterators.py](../../labs/questions/p03_generators_resources/p03_01_iterators.py)
- Solution: [labs/solutions/p03_generators_resources/p03_01_iterators.py](../../labs/solutions/p03_generators_resources/p03_01_iterators.py)
- Tests: [tests/labs/p03/test_p03_01_iterators.py](../../tests/labs/p03/test_p03_01_iterators.py)
- Run: `uv run pytest tests/labs/p03/test_p03_01_iterators.py --target=questions -v`

### P03.02: Generators, yield and lazy evaluation

- Objective: Process streams of data without materialising them in memory.
- Level: Beginner, 20 minutes
- Prerequisites: P03.01
- Question: [labs/questions/p03_generators_resources/p03_02_generators.py](../../labs/questions/p03_generators_resources/p03_02_generators.py)
- Solution: [labs/solutions/p03_generators_resources/p03_02_generators.py](../../labs/solutions/p03_generators_resources/p03_02_generators.py)
- Tests: [tests/labs/p03/test_p03_02_generators.py](../../tests/labs/p03/test_p03_02_generators.py)
- Run: `uv run pytest tests/labs/p03/test_p03_02_generators.py --target=questions -v`

### P03.03: Context managers, with and contextlib

- Objective: Guarantee setup and teardown around a block of code.
- Level: Intermediate, 20 minutes
- Prerequisites: P03.02
- Question: [labs/questions/p03_generators_resources/p03_03_context_managers.py](../../labs/questions/p03_generators_resources/p03_03_context_managers.py)
- Solution: [labs/solutions/p03_generators_resources/p03_03_context_managers.py](../../labs/solutions/p03_generators_resources/p03_03_context_managers.py)
- Tests: [tests/labs/p03/test_p03_03_context_managers.py](../../tests/labs/p03/test_p03_03_context_managers.py)
- Run: `uv run pytest tests/labs/p03/test_p03_03_context_managers.py --target=questions -v`

### P03.04: File streaming, exception chaining and cleanup

- Objective: Read and write files safely and keep the original cause of failures.
- Level: Intermediate, 20 minutes
- Prerequisites: P03.03
- Question: [labs/questions/p03_generators_resources/p03_04_files_and_errors.py](../../labs/questions/p03_generators_resources/p03_04_files_and_errors.py)
- Solution: [labs/solutions/p03_generators_resources/p03_04_files_and_errors.py](../../labs/solutions/p03_generators_resources/p03_04_files_and_errors.py)
- Tests: [tests/labs/p03/test_p03_04_files_and_errors.py](../../tests/labs/p03/test_p03_04_files_and_errors.py)
- Run: `uv run pytest tests/labs/p03/test_p03_04_files_and_errors.py --target=questions -v`

## P04: Concurrency, AsyncIO and HTTP Clients

**Objective:** Choose a concurrency model and call downstream services safely.

**Theory:** Days 4–5, topics 4.1–4.6 and 5.1–5.6. **Estimated time:** 120 minutes.

### P04.01: Reference counting, garbage collection and the GIL

- Objective: Observe how CPython frees memory and what the GIL does and does not protect.
- Level: Intermediate, 15 minutes
- Prerequisites: P01.02
- Question: [labs/questions/p04_concurrency_asyncio/p04_01_refcounting_gc_gil.py](../../labs/questions/p04_concurrency_asyncio/p04_01_refcounting_gc_gil.py)
- Solution: [labs/solutions/p04_concurrency_asyncio/p04_01_refcounting_gc_gil.py](../../labs/solutions/p04_concurrency_asyncio/p04_01_refcounting_gc_gil.py)
- Tests: [tests/labs/p04/test_p04_01_refcounting_gc_gil.py](../../tests/labs/p04/test_p04_01_refcounting_gc_gil.py)
- Run: `uv run pytest tests/labs/p04/test_p04_01_refcounting_gc_gil.py --target=questions -v`

### P04.02: Threads, processes, I/O-bound and CPU-bound work

- Objective: Choose threads or processes for a workload and use concurrent.futures.
- Level: Intermediate, 20 minutes
- Prerequisites: P04.01
- Question: [labs/questions/p04_concurrency_asyncio/p04_02_threads_and_processes.py](../../labs/questions/p04_concurrency_asyncio/p04_02_threads_and_processes.py)
- Solution: [labs/solutions/p04_concurrency_asyncio/p04_02_threads_and_processes.py](../../labs/solutions/p04_concurrency_asyncio/p04_02_threads_and_processes.py)
- Tests: [tests/labs/p04/test_p04_02_threads_and_processes.py](../../tests/labs/p04/test_p04_02_threads_and_processes.py)
- Run: `uv run pytest tests/labs/p04/test_p04_02_threads_and_processes.py --target=questions -v`

### P04.03: Race conditions, locks and thread safety

- Objective: Reproduce a race deterministically and remove it with a lock.
- Level: Intermediate, 20 minutes
- Prerequisites: P04.02
- Question: [labs/questions/p04_concurrency_asyncio/p04_03_thread_safety.py](../../labs/questions/p04_concurrency_asyncio/p04_03_thread_safety.py)
- Solution: [labs/solutions/p04_concurrency_asyncio/p04_03_thread_safety.py](../../labs/solutions/p04_concurrency_asyncio/p04_03_thread_safety.py)
- Tests: [tests/labs/p04/test_p04_03_thread_safety.py](../../tests/labs/p04/test_p04_03_thread_safety.py)
- Run: `uv run pytest tests/labs/p04/test_p04_03_thread_safety.py --target=questions -v`

### P04.04: Coroutines, await, tasks and the event loop

- Objective: Predict execution order and run independent I/O concurrently.
- Level: Intermediate, 20 minutes
- Prerequisites: P04.02
- Question: [labs/questions/p04_concurrency_asyncio/p04_04_coroutines.py](../../labs/questions/p04_concurrency_asyncio/p04_04_coroutines.py)
- Solution: [labs/solutions/p04_concurrency_asyncio/p04_04_coroutines.py](../../labs/solutions/p04_concurrency_asyncio/p04_04_coroutines.py)
- Tests: [tests/labs/p04/test_p04_04_coroutines.py](../../tests/labs/p04/test_p04_04_coroutines.py)
- Run: `uv run pytest tests/labs/p04/test_p04_04_coroutines.py --target=questions -v`

### P04.05: gather, TaskGroup and semaphores

- Objective: Control how concurrent tasks fail, how many run and how they are kept alive.
- Level: Advanced, 20 minutes
- Prerequisites: P04.04
- Question: [labs/questions/p04_concurrency_asyncio/p04_05_structured_concurrency.py](../../labs/questions/p04_concurrency_asyncio/p04_05_structured_concurrency.py)
- Solution: [labs/solutions/p04_concurrency_asyncio/p04_05_structured_concurrency.py](../../labs/solutions/p04_concurrency_asyncio/p04_05_structured_concurrency.py)
- Tests: [tests/labs/p04/test_p04_05_structured_concurrency.py](../../tests/labs/p04/test_p04_05_structured_concurrency.py)
- Run: `uv run pytest tests/labs/p04/test_p04_05_structured_concurrency.py --target=questions -v`

### P04.06: Reusable HTTPX clients, timeouts, retries and cancellation

- Objective: Call a downstream HTTP service without hanging, hammering it or blocking the loop.
- Level: Advanced, 25 minutes
- Prerequisites: P04.05
- Question: [labs/questions/p04_concurrency_asyncio/p04_06_resilient_http_client.py](../../labs/questions/p04_concurrency_asyncio/p04_06_resilient_http_client.py)
- Solution: [labs/solutions/p04_concurrency_asyncio/p04_06_resilient_http_client.py](../../labs/solutions/p04_concurrency_asyncio/p04_06_resilient_http_client.py)
- Tests: [tests/labs/p04/test_p04_06_resilient_http_client.py](../../tests/labs/p04/test_p04_06_resilient_http_client.py)
- Run: `uv run pytest tests/labs/p04/test_p04_06_resilient_http_client.py --target=questions -v`

## P05: FastAPI and Pydantic

**Objective:** Understand the ASGI stack and build validated HTTP APIs.

**Theory:** Day 6, topics 6.1–6.5. **Estimated time:** 90 minutes.

### P05.01: WSGI, ASGI, Uvicorn, Starlette and FastAPI

- Objective: Explain what sits between a socket and a FastAPI endpoint.
- Level: Intermediate, 15 minutes
- Prerequisites: P04.04
- Question: [labs/questions/p05_fastapi_pydantic/p05_01_asgi_and_wsgi.py](../../labs/questions/p05_fastapi_pydantic/p05_01_asgi_and_wsgi.py)
- Solution: [labs/solutions/p05_fastapi_pydantic/p05_01_asgi_and_wsgi.py](../../labs/solutions/p05_fastapi_pydantic/p05_01_asgi_and_wsgi.py)
- Tests: [tests/labs/p05/test_p05_01_asgi_and_wsgi.py](../../tests/labs/p05/test_p05_01_asgi_and_wsgi.py)
- Run: `uv run pytest tests/labs/p05/test_p05_01_asgi_and_wsgi.py --target=questions -v`

### P05.02: Ticket CRUD with APIRouter and OpenAPI

- Objective: Build a REST resource and read the generated API contract.
- Level: Intermediate, 30 minutes
- Prerequisites: P05.01
- Question: [labs/questions/p05_fastapi_pydantic/p05_02_ticket_crud.py](../../labs/questions/p05_fastapi_pydantic/p05_02_ticket_crud.py)
- Solution: [labs/solutions/p05_fastapi_pydantic/p05_02_ticket_crud.py](../../labs/solutions/p05_fastapi_pydantic/p05_02_ticket_crud.py)
- Tests: [tests/labs/p05/test_p05_02_ticket_crud.py](../../tests/labs/p05/test_p05_02_ticket_crud.py)
- Run: `uv run pytest tests/labs/p05/test_p05_02_ticket_crud.py --target=questions -v`

### P05.03: def versus async def endpoints

- Objective: Choose the endpoint style that never blocks the event loop.
- Level: Intermediate, 20 minutes
- Prerequisites: P05.02, P04.06
- Question: [labs/questions/p05_fastapi_pydantic/p05_03_sync_and_async_endpoints.py](../../labs/questions/p05_fastapi_pydantic/p05_03_sync_and_async_endpoints.py)
- Solution: [labs/solutions/p05_fastapi_pydantic/p05_03_sync_and_async_endpoints.py](../../labs/solutions/p05_fastapi_pydantic/p05_03_sync_and_async_endpoints.py)
- Tests: [tests/labs/p05/test_p05_03_sync_and_async_endpoints.py](../../tests/labs/p05/test_p05_03_sync_and_async_endpoints.py)
- Run: `uv run pytest tests/labs/p05/test_p05_03_sync_and_async_endpoints.py --target=questions -v`

### P05.04: Pydantic v2 schemas, validators and serialization

- Objective: Validate input at the boundary and never serialise secrets.
- Level: Intermediate, 25 minutes
- Prerequisites: P05.02
- Question: [labs/questions/p05_fastapi_pydantic/p05_04_pydantic_schemas.py](../../labs/questions/p05_fastapi_pydantic/p05_04_pydantic_schemas.py)
- Solution: [labs/solutions/p05_fastapi_pydantic/p05_04_pydantic_schemas.py](../../labs/solutions/p05_fastapi_pydantic/p05_04_pydantic_schemas.py)
- Tests: [tests/labs/p05/test_p05_04_pydantic_schemas.py](../../tests/labs/p05/test_p05_04_pydantic_schemas.py)
- Run: `uv run pytest tests/labs/p05/test_p05_04_pydantic_schemas.py --target=questions -v`

## P06: Dependency Injection and Application Lifecycle

**Objective:** Structure an application: dependencies, lifecycle, middleware and errors.

**Theory:** Day 7, topics 7.1–7.5. **Estimated time:** 90 minutes.

### P06.01: Depends, nested dependencies, caching and yield

- Objective: Compose request-scoped resources with deterministic cleanup.
- Level: Intermediate, 30 minutes
- Prerequisites: P05.02, P03.03
- Question: [labs/questions/p06_dependency_injection/p06_01_dependency_injection.py](../../labs/questions/p06_dependency_injection/p06_01_dependency_injection.py)
- Solution: [labs/solutions/p06_dependency_injection/p06_01_dependency_injection.py](../../labs/solutions/p06_dependency_injection/p06_01_dependency_injection.py)
- Tests: [tests/labs/p06/test_p06_01_dependency_injection.py](../../tests/labs/p06/test_p06_01_dependency_injection.py)
- Run: `uv run pytest tests/labs/p06/test_p06_01_dependency_injection.py --target=questions -v`

### P06.02: Application lifespan and shutdown cleanup

- Objective: Initialise shared resources once and always release what was started.
- Level: Intermediate, 20 minutes
- Prerequisites: P06.01
- Question: [labs/questions/p06_dependency_injection/p06_02_lifespan.py](../../labs/questions/p06_dependency_injection/p06_02_lifespan.py)
- Solution: [labs/solutions/p06_dependency_injection/p06_02_lifespan.py](../../labs/solutions/p06_dependency_injection/p06_02_lifespan.py)
- Tests: [tests/labs/p06/test_p06_02_lifespan.py](../../tests/labs/p06/test_p06_02_lifespan.py)
- Run: `uv run pytest tests/labs/p06/test_p06_02_lifespan.py --target=questions -v`

### P06.03: Middleware order and correlation ids

- Objective: Add cross-cutting behaviour and reason about the order in which it runs.
- Level: Intermediate, 20 minutes
- Prerequisites: P06.01
- Question: [labs/questions/p06_dependency_injection/p06_03_middleware.py](../../labs/questions/p06_dependency_injection/p06_03_middleware.py)
- Solution: [labs/solutions/p06_dependency_injection/p06_03_middleware.py](../../labs/solutions/p06_dependency_injection/p06_03_middleware.py)
- Tests: [tests/labs/p06/test_p06_03_middleware.py](../../tests/labs/p06/test_p06_03_middleware.py)
- Run: `uv run pytest tests/labs/p06/test_p06_03_middleware.py --target=questions -v`

### P06.04: Exception handlers, logging and configuration

- Objective: Return consistent errors without leaking internals, and validate configuration.
- Level: Intermediate, 20 minutes
- Prerequisites: P06.03
- Question: [labs/questions/p06_dependency_injection/p06_04_errors_logging_config.py](../../labs/questions/p06_dependency_injection/p06_04_errors_logging_config.py)
- Solution: [labs/solutions/p06_dependency_injection/p06_04_errors_logging_config.py](../../labs/solutions/p06_dependency_injection/p06_04_errors_logging_config.py)
- Tests: [tests/labs/p06/test_p06_04_errors_logging_config.py](../../tests/labs/p06/test_p06_04_errors_logging_config.py)
- Run: `uv run pytest tests/labs/p06/test_p06_04_errors_logging_config.py --target=questions -v`

## P07: SQLAlchemy and PostgreSQL

**Objective:** Model, query and update relational data correctly under concurrency.

**Theory:** Day 8, topics 8.1–8.5. **Estimated time:** 120 minutes.

### P07.01: ORM models, Engine, connection pool and sessions

- Objective: Map two related tables and manage engine and session lifetimes.
- Level: Intermediate, 20 minutes
- Prerequisites: P06.01
- Question: [labs/questions/p07_sqlalchemy_postgresql/p07_01_orm_engine_sessions.py](../../labs/questions/p07_sqlalchemy_postgresql/p07_01_orm_engine_sessions.py)
- Solution: [labs/solutions/p07_sqlalchemy_postgresql/p07_01_orm_engine_sessions.py](../../labs/solutions/p07_sqlalchemy_postgresql/p07_01_orm_engine_sessions.py)
- Tests: [tests/labs/p07/test_p07_01_orm_engine_sessions.py](../../tests/labs/p07/test_p07_01_orm_engine_sessions.py), [tests/labs/p07/test_p07_01_orm_engine_sessions_postgres.py](../../tests/labs/p07/test_p07_01_orm_engine_sessions_postgres.py)
- Run: `uv run pytest tests/labs/p07/test_p07_01_orm_engine_sessions.py --target=questions -v`
- PostgreSQL ([setup](postgresql_setup.md)): `uv run pytest tests/labs/p07/test_p07_01_orm_engine_sessions_postgres.py --target=questions -v`

### P07.02: AsyncSession CRUD, flush, commit and rollback

- Objective: Keep related changes atomic in asynchronous code.
- Level: Intermediate, 25 minutes
- Prerequisites: P07.01, P04.04
- Question: [labs/questions/p07_sqlalchemy_postgresql/p07_02_crud_and_transactions.py](../../labs/questions/p07_sqlalchemy_postgresql/p07_02_crud_and_transactions.py)
- Solution: [labs/solutions/p07_sqlalchemy_postgresql/p07_02_crud_and_transactions.py](../../labs/solutions/p07_sqlalchemy_postgresql/p07_02_crud_and_transactions.py)
- Tests: [tests/labs/p07/test_p07_02_crud_and_transactions.py](../../tests/labs/p07/test_p07_02_crud_and_transactions.py), [tests/labs/p07/test_p07_02_crud_and_transactions_postgres.py](../../tests/labs/p07/test_p07_02_crud_and_transactions_postgres.py)
- Run: `uv run pytest tests/labs/p07/test_p07_02_crud_and_transactions.py --target=questions -v`
- PostgreSQL ([setup](postgresql_setup.md)): `uv run pytest tests/labs/p07/test_p07_02_crud_and_transactions_postgres.py --target=questions -v`

### P07.03: Isolation levels, concurrent updates and session safety

- Objective: Prevent lost updates and know what PostgreSQL isolation levels guarantee.
- Level: Advanced, 25 minutes
- Prerequisites: P07.02, P04.03
- Question: [labs/questions/p07_sqlalchemy_postgresql/p07_03_isolation_and_concurrency.py](../../labs/questions/p07_sqlalchemy_postgresql/p07_03_isolation_and_concurrency.py)
- Solution: [labs/solutions/p07_sqlalchemy_postgresql/p07_03_isolation_and_concurrency.py](../../labs/solutions/p07_sqlalchemy_postgresql/p07_03_isolation_and_concurrency.py)
- Tests: [tests/labs/p07/test_p07_03_isolation_and_concurrency.py](../../tests/labs/p07/test_p07_03_isolation_and_concurrency.py), [tests/labs/p07/test_p07_03_isolation_and_concurrency_postgres.py](../../tests/labs/p07/test_p07_03_isolation_and_concurrency_postgres.py)
- Run: `uv run pytest tests/labs/p07/test_p07_03_isolation_and_concurrency.py --target=questions -v`
- PostgreSQL ([setup](postgresql_setup.md)): `uv run pytest tests/labs/p07/test_p07_03_isolation_and_concurrency_postgres.py --target=questions -v`

### P07.04: N+1 queries, eager loading, indexes and pagination

- Objective: Count the queries your code issues and reduce them.
- Level: Advanced, 25 minutes
- Prerequisites: P07.01
- Question: [labs/questions/p07_sqlalchemy_postgresql/p07_04_query_performance.py](../../labs/questions/p07_sqlalchemy_postgresql/p07_04_query_performance.py)
- Solution: [labs/solutions/p07_sqlalchemy_postgresql/p07_04_query_performance.py](../../labs/solutions/p07_sqlalchemy_postgresql/p07_04_query_performance.py)
- Tests: [tests/labs/p07/test_p07_04_query_performance.py](../../tests/labs/p07/test_p07_04_query_performance.py), [tests/labs/p07/test_p07_04_query_performance_postgres.py](../../tests/labs/p07/test_p07_04_query_performance_postgres.py)
- Run: `uv run pytest tests/labs/p07/test_p07_04_query_performance.py --target=questions -v`
- PostgreSQL ([setup](postgresql_setup.md)): `uv run pytest tests/labs/p07/test_p07_04_query_performance_postgres.py --target=questions -v`

### P07.05: FastAPI with a repository and service layer

- Objective: Connect the HTTP layer to the database with clear responsibilities.
- Level: Advanced, 25 minutes
- Prerequisites: P06.01, P07.01
- Question: [labs/questions/p07_sqlalchemy_postgresql/p07_05_fastapi_repository_service.py](../../labs/questions/p07_sqlalchemy_postgresql/p07_05_fastapi_repository_service.py)
- Solution: [labs/solutions/p07_sqlalchemy_postgresql/p07_05_fastapi_repository_service.py](../../labs/solutions/p07_sqlalchemy_postgresql/p07_05_fastapi_repository_service.py)
- Tests: [tests/labs/p07/test_p07_05_fastapi_repository_service.py](../../tests/labs/p07/test_p07_05_fastapi_repository_service.py), [tests/labs/p07/test_p07_05_fastapi_repository_service_postgres.py](../../tests/labs/p07/test_p07_05_fastapi_repository_service_postgres.py)
- Run: `uv run pytest tests/labs/p07/test_p07_05_fastapi_repository_service.py --target=questions -v`
- PostgreSQL ([setup](postgresql_setup.md)): `uv run pytest tests/labs/p07/test_p07_05_fastapi_repository_service_postgres.py --target=questions -v`

## P08: Testing, Security and Production AI Backend

**Objective:** Secure, test and operate a backend that depends on an AI provider.

**Theory:** Days 9–10, topics 9.1–9.6 and 10.1–10.6. **Estimated time:** 150 minutes.

### P08.01: JWT, OAuth2 password flow, RBAC and tenant isolation

- Objective: Authenticate callers and authorise every access to tenant data.
- Level: Advanced, 30 minutes
- Prerequisites: P06.01, P05.04
- Question: [labs/questions/p08_production_ai_backend/p08_01_auth_rbac_tenancy.py](../../labs/questions/p08_production_ai_backend/p08_01_auth_rbac_tenancy.py)
- Solution: [labs/solutions/p08_production_ai_backend/p08_01_auth_rbac_tenancy.py](../../labs/solutions/p08_production_ai_backend/p08_01_auth_rbac_tenancy.py)
- Tests: [tests/labs/p08/test_p08_01_auth_rbac_tenancy.py](../../tests/labs/p08/test_p08_01_auth_rbac_tenancy.py)
- Run: `uv run pytest tests/labs/p08/test_p08_01_auth_rbac_tenancy.py --target=questions -v`

### P08.02: Fixtures, parametrization, mocks, clients and overrides

- Objective: Test an API in isolation from its external services.
- Level: Intermediate, 20 minutes
- Prerequisites: P06.01, P04.06
- Question: [labs/questions/p08_production_ai_backend/p08_02_testing_techniques.py](../../labs/questions/p08_production_ai_backend/p08_02_testing_techniques.py)
- Solution: [labs/solutions/p08_production_ai_backend/p08_02_testing_techniques.py](../../labs/solutions/p08_production_ai_backend/p08_02_testing_techniques.py)
- Tests: [tests/labs/p08/test_p08_02_testing_techniques.py](../../tests/labs/p08/test_p08_02_testing_techniques.py)
- Run: `uv run pytest tests/labs/p08/test_p08_02_testing_techniques.py --target=questions -v`

### P08.03: Idempotency keys and HTTP correctness

- Objective: Make a non-idempotent POST safe to retry.
- Level: Advanced, 20 minutes
- Prerequisites: P05.04, P04.03
- Question: [labs/questions/p08_production_ai_backend/p08_03_idempotency.py](../../labs/questions/p08_production_ai_backend/p08_03_idempotency.py)
- Solution: [labs/solutions/p08_production_ai_backend/p08_03_idempotency.py](../../labs/solutions/p08_production_ai_backend/p08_03_idempotency.py)
- Tests: [tests/labs/p08/test_p08_03_idempotency.py](../../tests/labs/p08/test_p08_03_idempotency.py)
- Run: `uv run pytest tests/labs/p08/test_p08_03_idempotency.py --target=questions -v`

### P08.04: Uvicorn workers, process isolation and resource budgets

- Objective: Size a deployment and explain why in-process state does not scale out.
- Level: Intermediate, 15 minutes
- Prerequisites: P04.02, P07.01
- Question: [labs/questions/p08_production_ai_backend/p08_04_workers_and_scaling.py](../../labs/questions/p08_production_ai_backend/p08_04_workers_and_scaling.py)
- Solution: [labs/solutions/p08_production_ai_backend/p08_04_workers_and_scaling.py](../../labs/solutions/p08_production_ai_backend/p08_04_workers_and_scaling.py)
- Tests: [tests/labs/p08/test_p08_04_workers_and_scaling.py](../../tests/labs/p08/test_p08_04_workers_and_scaling.py)
- Run: `uv run pytest tests/labs/p08/test_p08_04_workers_and_scaling.py --target=questions -v`

### P08.05: BackgroundTasks versus a durable queue

- Objective: Know which work may be lost and which must survive a restart.
- Level: Advanced, 20 minutes
- Prerequisites: P05.02, P03.04
- Question: [labs/questions/p08_production_ai_backend/p08_05_background_and_queues.py](../../labs/questions/p08_production_ai_backend/p08_05_background_and_queues.py)
- Solution: [labs/solutions/p08_production_ai_backend/p08_05_background_and_queues.py](../../labs/solutions/p08_production_ai_backend/p08_05_background_and_queues.py)
- Tests: [tests/labs/p08/test_p08_05_background_and_queues.py](../../tests/labs/p08/test_p08_05_background_and_queues.py)
- Run: `uv run pytest tests/labs/p08/test_p08_05_background_and_queues.py --target=questions -v`

### P08.06: TTL cache, rate limiting, backpressure, health and structured logs

- Objective: Protect a service from overload and make its state observable.
- Level: Advanced, 20 minutes
- Prerequisites: P06.04, P04.05
- Question: [labs/questions/p08_production_ai_backend/p08_06_resilience_and_observability.py](../../labs/questions/p08_production_ai_backend/p08_06_resilience_and_observability.py)
- Solution: [labs/solutions/p08_production_ai_backend/p08_06_resilience_and_observability.py](../../labs/solutions/p08_production_ai_backend/p08_06_resilience_and_observability.py)
- Tests: [tests/labs/p08/test_p08_06_resilience_and_observability.py](../../tests/labs/p08/test_p08_06_resilience_and_observability.py)
- Run: `uv run pytest tests/labs/p08/test_p08_06_resilience_and_observability.py --target=questions -v`

### P08.07: LLM integration with structured output, SSE, evaluation and safety

- Objective: Treat a model as an unreliable external service whose output must be validated.
- Level: Advanced, 25 minutes
- Prerequisites: P08.06, P04.06, P05.04
- Question: [labs/questions/p08_production_ai_backend/p08_07_llm_backend.py](../../labs/questions/p08_production_ai_backend/p08_07_llm_backend.py)
- Solution: [labs/solutions/p08_production_ai_backend/p08_07_llm_backend.py](../../labs/solutions/p08_production_ai_backend/p08_07_llm_backend.py)
- Tests: [tests/labs/p08/test_p08_07_llm_backend.py](../../tests/labs/p08/test_p08_07_llm_backend.py)
- Run: `uv run pytest tests/labs/p08/test_p08_07_llm_backend.py --target=questions -v`
