
from typing import Dict, Callable, Any, List, Optional

class WorkflowGraph:
    def __init__(self):
        self.nodes = {}                # Node name -> function
        self.edges = {}                # Node name -> next node
        self.start_node = None

    def add_node(self, name: str, func: Callable):
        self.nodes[name] = func
        if self.start_node is None:
            self.start_node = name

    def add_edge(self, src: str, dst: str):
        self.edges[src] = dst


class WorkflowRunner:
    def __init__(self, graph: WorkflowGraph):
        self.graph = graph
        self.log: List[str] = []

    def run(self, state: Dict[str, Any]):
        current = self.graph.start_node
        visited_loops = 0

        while current:
            func = self.graph.nodes[current]
            state = func(state)       
            self.log.append(f"Executed: {current}, state = {state}")

            # Looping logic 
            loop_condition = (
            "quality_score" in state
            and state["quality_score"] < state.get("threshold", 7)
)

# Only loop if current node is `suggest_improvements`
            if current == "suggest_improvements" and loop_condition:
                visited_loops += 1
                if visited_loops < 5:   # safety stop
                    current = "suggest_improvements"
                continue

            # Normal transitions
            current = self.graph.edges.get(current)

        return state, self.log
