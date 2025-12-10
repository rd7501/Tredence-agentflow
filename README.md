# Mini Agent Workflow Engine

A tiny FastAPI-based example that demonstrates a simple "mini code-review" workflow. The project creates an in-memory workflow graph that extracts functions from source code, computes a basic complexity metric, detects issues, and suggests improvements repeatedly until a quality threshold or safety limit is reached.

**Files:**
- `app/main.py`: FastAPI app exposing the HTTP endpoint `POST /graph/run`.
- `app/engine.py`: `WorkflowGraph` and `WorkflowRunner` which execute the workflow nodes.
- `app/workflows.py`: Builds the static workflow graph (extract  complexity  issues  suggest_improvements).
- `app/tools.py`: Node implementations used by the workflow (extract, check complexity, detect issues, suggest improvements).
- `app/models.py`: Pydantic models for request/response (`GraphRunRequest`, `RunResponse`).

**Prerequisites:**
- Python 3.8 or newer.
- `pip` available in your PATH.

**Install dependencies** (recommended from project root where the `app` folder lives):

```powershell
# From project root (example path shown):
Set-Location 'C:\Users\ramdw\Desktop\Tredence\Tredence'

# install dependencies from requirements.txt
pip install -r requirements.txt
```

If you prefer to install manually (you already did this):

```powershell
pip install fastapi uvicorn
```

**Run the server** (from the project root so `app` is importable):

```powershell
# start the FastAPI app with uvicorn
python -m uvicorn app.main:app --reload --port 8000
```

Alternative (if you encounter import issues):

```powershell
# change into the app folder and run
Set-Location .\app
python -m uvicorn main:app --reload --port 8000
```

**Test the endpoint**

- Endpoint: `POST http://127.0.0.1:8000/graph/run`
- Example request body JSON:

```json
{
  "initial_state": {
    "code": "def foo():\n    pass",
    "quality_score": 0,
    "threshold": 7
  }
}
```

- PowerShell `Invoke-RestMethod` one-liner:

```powershell
Invoke-RestMethod -Method Post -Uri 'http://127.0.0.1:8000/graph/run' -ContentType 'application/json' -Body '{"initial_state":{"code":"def foo():\n    pass","quality_score":0,"threshold":7}}'
```

- Or use `curl.exe` from PowerShell:

```powershell
curl.exe -X POST "http://127.0.0.1:8000/graph/run" -H "Content-Type: application/json" -d "{\"initial_state\":{\"code\":\"def foo():\\n    pass\",\"quality_score\":0,\"threshold\":7}}"
```

**Expected behavior**
- The workflow will run these nodes in order: `extract`  `complexity`  `issues`  `suggest_improvements`.
- `suggest_improvements` increments `quality_score` by `2` per iteration; the runner includes a safety stop after several loops.
- Response is a JSON object with `final_state` (the resulting state dict) and `logs` (execution trace).

**Troubleshooting**
- `ModuleNotFoundError: No module named 'app'`: ensure you ran uvicorn from the parent folder that contains the `app` directory, or run from inside `app` as shown above.
- `uvicorn` not found: confirm you installed it with the same Python interpreter used to run `python` (try `python -m pip show uvicorn`).

**Additions you may want**
- Create a `requirements.txt` (included in this repo) to make installs reproducible.
- Optionally wrap startup steps in a short `run.ps1` script for convenience.

Enjoy — ask me to add the `run.ps1` script or to pin dependency versions in `requirements.txt` if you want.
