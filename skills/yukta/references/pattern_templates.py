"""
Yukta Pipeline Pattern Templates
=================================
Reusable code templates for common pipeline patterns.
"""

import asyncio
from concurrent.futures import ThreadPoolExecutor
from typing import List, Dict, Any, Callable

# =============================================================================
# Template 1: Sequential Pipeline
# =============================================================================

def sequential_pipeline(agents: List, initial_message: str) -> Dict[str, Any]:
    """
    Run multiple agents sequentially, passing output to next.
    """
    results = []
    current_message = initial_message

    for i, agent in enumerate(agents):
        result = agent.run(current_message)
        results.append(result)
        current_message = f"Previous result: {result.get('response', '')}"

    return {
        "all_results": results,
        "final_result": results[-1] if results else None
    }


# =============================================================================
# Template 2: Parallel Pipeline
# =============================================================================

async def parallel_pipeline_async(agents: List, message: str) -> Dict[str, Any]:
    """
    Run multiple agents in parallel (async).
    """
    tasks = [agent.run(message) for agent in agents]
    results = await asyncio.gather(*tasks, return_exceptions=True)

    successful = [r for r in results if not isinstance(r, Exception)]
    failed = [r for r in results if isinstance(r, Exception)]

    return {
        "total": len(results),
        "successful": len(successful),
        "failed": len(failed),
        "results": results
    }


def parallel_pipeline_sync(agents: List, message: str, max_workers: int = 3) -> Dict[str, Any]:
    """
    Run multiple agents in parallel (sync with ThreadPoolExecutor).
    """
    with ThreadPoolExecutor(max_workers=max_workers) as executor:
        futures = [executor.submit(agent.run, message) for agent in agents]
        results = [f.result() for f in futures]

    return {"results": results, "count": len(results)}


# =============================================================================
# Template 3: Tool-Based Pipeline
# =============================================================================

def tool_pipeline(processor, tool_calls: List[Dict]) -> List[Any]:
    """
    Execute multiple tools in parallel via ToolProcessor.
    """
    results = processor.execute_tools(tool_calls)
    return results


# =============================================================================
# Template 4: Conditional Pipeline
# =============================================================================

def conditional_pipeline(
    classifier_agent,
    branches: Dict[str, Any],
    message: str
) -> Dict[str, Any]:
    """
    Classify input and route to appropriate branch.
    branches: {"category": agent, ...}
    """
    result = classifier_agent.run(f"Classify: {message}")
    category = result.get("response", "").lower()

    for key, agent in branches.items():
        if key in category:
            return agent.run(message)

    # Default branch
    return branches.get("default", branches.get(list(branches.keys())[0])).run(message)


# =============================================================================
# Template 5: Multi-Stage Pipeline
# =============================================================================

def multi_stage_pipeline(
    stages: List[Dict[str, Any]],
    initial_input: str
) -> Dict[str, Any]:
    """
    Run distinct phases: planning -> execution -> validation.
    stages: [{"name": str, "agent": agent, "transform": callable}]
    """
    context = initial_input
    results = []

    for stage in stages:
        transform = stage.get("transform", lambda x: x)
        transformed_input = transform(context)

        result = stage["agent"].run(transformed_input)
        results.append({
            "stage": stage["name"],
            "result": result
        })

        context = result.get("response", "")

    return {
        "stages": results,
        "final_output": context
    }


# =============================================================================
# Template 6: Memory-Connected Pipeline
# =============================================================================

def memory_pipeline(agents: List, message: str, memory) -> Dict[str, Any]:
    """
    Share memory across agents in pipeline.
    """
    for agent in agents:
        agent.set_memory(memory)

    results = []
    for agent in agents:
        result = agent.run(message)
        results.append(result)
        message = result.get("response", "")

    return {"results": results, "memory": memory}


# =============================================================================
# Template 7: Retry Pipeline
# =============================================================================

def retry_pipeline(
    agent,
    message: str,
    max_retries: int = 3,
    retry_on: Callable[[Exception], bool] = lambda e: True
) -> Dict[str, Any]:
    """
    Run agent with retry logic.
    """
    last_error = None

    for attempt in range(max_retries):
        try:
            result = agent.run(message)
            if result.get("success", True):
                result["attempts"] = attempt + 1
                return result
        except Exception as e:
            last_error = e
            if not retry_on(e):
                raise

    return {
        "success": False,
        "error": str(last_error),
        "attempts": max_retries
    }


# =============================================================================
# Template 8: Team-Based Pipeline
# =============================================================================

def team_pipeline(team_data, ecosystem, llm_client, initial_message: str) -> Dict[str, Any]:
    """
    Run multi-agent team with orchestration.
    """
    from yukta.api import GroupChatSession, aggregate_results

    session = GroupChatSession(team_data, ecosystem, llm_client)
    result = session.run(initial_message, max_turns=10)

    return result


# =============================================================================
# Template 9: Composite Pipeline (Combine patterns)
# =============================================================================

def composite_pipeline(
    gather_agents: List,
    process_agent,
    validate_agents: List,
    initial_input: str
) -> Dict[str, Any]:
    """
    Complex pipeline: parallel gather -> sequential process -> parallel validate.
    """
    # Stage 1: Parallel gather
    with ThreadPoolExecutor(max_workers=len(gather_agents)) as executor:
        gather_results = list(executor.map(lambda a: a.run(initial_input), gather_agents))

    gathered_data = aggregate_results(gather_results)
    processed_input = f"Gathered: {gathered_data}"

    # Stage 2: Sequential process
    process_result = process_agent.run(processed_input)

    # Stage 3: Parallel validate
    with ThreadPoolExecutor(max_workers=len(validate_agents)) as executor:
        validate_results = list(executor.map(
            lambda a: a.run(process_result.get("response", "")),
            validate_agents
        ))

    return {
        "gathered": gathered_data,
        "processed": process_result,
        "validated": aggregate_results(validate_results)
    }


# =============================================================================
# Helper: Result Aggregation
# =============================================================================

def simple_aggregate(results: List[Dict]) -> Dict[str, Any]:
    """
    Simple aggregation of results.
    """
    return {
        "count": len(results),
        "responses": [r.get("response", "") for r in results],
        "tool_calls": [r.get("tool_calls", []) for r in results]
    }


# =============================================================================
# Usage Examples
# =============================================================================

if __name__ == "__main__":
    print("Yukta Pipeline Templates")
    print("=" * 40)
    print("Import and use with your agents:")
    print()
    print("  from pattern_templates import sequential_pipeline")
    print("  result = sequential_pipeline([agent_a, agent_b], 'task')")
    print()
    print("Available templates:")
    print("  - sequential_pipeline")
    print("  - parallel_pipeline_async / parallel_pipeline_sync")
    print("  - tool_pipeline")
    print("  - conditional_pipeline")
    print("  - multi_stage_pipeline")
    print("  - memory_pipeline")
    print("  - retry_pipeline")
    print("  - team_pipeline")
    print("  - composite_pipeline")