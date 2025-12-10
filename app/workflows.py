
from app.tools import *
from app.engine import WorkflowGraph

def create_code_review_workflow():
    g = WorkflowGraph()
    g.add_node("extract", extract_functions)
    g.add_node("complexity", check_complexity)
    g.add_node("issues", detect_issues)
    g.add_node("suggest_improvements", suggest_improvements)

    g.add_edge("extract", "complexity")
    g.add_edge("complexity", "issues")
    g.add_edge("issues", "suggest_improvements")
   
    return g
