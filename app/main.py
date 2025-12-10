
from fastapi import FastAPI
from app.workflows import create_code_review_workflow
from app.engine import WorkflowRunner
from app.models import GraphRunRequest, RunResponse

app = FastAPI(title="Mini Agent Workflow Engine")


stored_graph = create_code_review_workflow()

@app.post("/graph/run", response_model=RunResponse)
def run_graph(req: GraphRunRequest):
    runner = WorkflowRunner(stored_graph)
    final_state, logs = runner.run(req.initial_state)
    return RunResponse(final_state=final_state, logs=logs)
