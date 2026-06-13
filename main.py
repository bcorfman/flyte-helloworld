from flytekit import task, workflow


@task
def hello_world() -> str:
    return "Hello World!"


@workflow
def hello_world_wf() -> str:
    res = hello_world()
    return res


if __name__ == "__main__":
    print(f"Running hello_world_wf() -> {hello_world_wf()}")
