import time
from graph.workflow import build_workflow

workflow = build_workflow()
start = time.perf_counter()

for step in workflow.stream(
    {"customer_query": "My payment was deducted but my order was not confirmed."},
    stream_mode="updates"
):
    print(list(step), f"finished at {time.perf_counter() - start:.1f}s")