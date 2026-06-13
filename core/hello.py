from flytekit import task, workflow


@task
def hello_world():
    return "Hello World!"


@workflow
def hello_world_wf():
    res = hello_world()
    return res
