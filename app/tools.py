

def extract_functions(state):
    code = state.get("code", "")
    functions = [line.strip() for line in code.split("\n") if line.startswith("def")]
    state["function_count"] = len(functions)
    return state

def check_complexity(state):
  
    state["complexity"] = state.get("function_count", 0) * 3
    return state

def detect_issues(state):
   
    state["issues"] = state.get("function_count", 0)
    return state

def suggest_improvements(state):
    
    state["quality_score"] = state.get("quality_score", 0) + 2
    return state
