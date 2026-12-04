# Yukta complete API reference

This is the retained full manual. The parent `SKILL.md` routes to the relevant
section so this entire file does not need to enter context for every Yukta task.

## Section index

- 1–4: imports, agents, tools, memory, chat, and LLM clients
- 5: ecosystem YAML format
- 6–7: pipeline patterns and decision guide
- 8–11: errors, logging, tracing, compiler, and index
- 12–15: recipes, builders, auto-team design, and execution context
- 16–19: runtime orchestration, run registry, activity log, and lifecycle state

A comprehensive guide to the yukta module for planning and implementing any pipeline.

**Version:** 2.1.0 | **Python:** 3.8+

---

## 1. Quick Reference

### Import Core Module
```python
from yukta import (
    Agent, AgentBuilder, AgentCallbackHandler, create_agent, AgentConfig,
    SystemPrompt,
    Tool, ToolParameter, ToolProcessor, ToolType, create_custom_tool,
    Memory, MemoryConfig, create_memory, load_memory,
    Chat, ChatManager,
    Config, setup_logging, load_json, save_json,
)
# NOT top-level: from yukta.core.storage import BaseStorageBackend, JSONFileStorage
```

### Import Ecosystem API
```python
from yukta.api import (
    # Loading
    load_ecosystem, load_agent, load_skill, load_tool, load_team,
    load_skills_from_index, load_all_tools, load_all_agents, load_all_teams,
    list_agents, list_skills, list_tools, list_teams,
    # Execution
    run_agent, run_agent_with_task, run_tool, build_and_run_agent,
    aggregate_results,
    # Orchestration
    GroupChatSession, LeaderCoordinator, run_team, SpeakerSelector,
    # Validation
    validate_ecosystem, validate_agent, validate_tool, validate_team,
    validate_agent_permissions, validate_agent_level, validate_tool_access,
    # Transformation
    transform_agent, transform_tool, transform_tools_processor,
    transform_bootstrap, transform_agent_system_prompt, transform_agent_config,
    # Allocation
    allocate_skills_for_task, get_available_skills_for_agent,
    get_agent_tools, can_agent_perform_action,
    # Compiler
    compile_ecosystem, generate_index,
    # Logging
    get_logger, log_event, generate_event_banner,
    # Models
    AgentLevel, ToolType, TeamStructure, PermissionLevel,
    ApprovalStatus, HitlMode,
    # Data classes
    AgentData, ToolData, SkillData, TeamData, TeamSession,
    LeaderBrief, AgentReport, BootstrapConfig,
)
```

### Availability Flags
```python
from yukta import (
    MEMORY_AVAILABLE,    # True if memory module works
    CHAT_AVAILABLE,      # True if chat module works
    ECOSYSTEM_AVAILABLE, # True if ecosystem loading works (deprecated api)
    API_AVAILABLE,       # True if API module works (primary)
)
```

---

## 2. Core Components

### 2.1 Agent System

#### Agent (full constructor)
```python
from yukta import Agent, SystemPrompt, ToolProcessor, AgentConfig, AgentCallbackHandler

agent = Agent(
    agent_name="MyAgent",
    system_prompt=SystemPrompt("custom", "You are a helpful assistant."),
    tools_processor=ToolProcessor(),
    config=AgentConfig(log_level=logging.INFO),
    agent_id="optional-id",
    llm_client=client,
    memory=memory,              # Optional Memory instance
    use_memory_cache=True,      # Enable KV cache integration
    callbacks=AgentCallbackHandler(),  # Lifecycle hooks
    permission_level="basic",   # "basic", "extended", or "admin"
)

# Run with LLM (tool-calling loop, continuation handling)
result = agent.run("Hello")

# Invoke modes:
result = agent.invoke("question")                          # LLM with tools (default)
result = agent.invoke("question", use_llm=True)            # LLM without tools
result = agent.invoke("q", tool_name="t", tool_arguments={"k":"v"})  # Direct tool

# Simple chat
result = agent.send_message("Hello")

# Tool management
agent.add_tool(tool)
agent.remove_tool("tool_name")
tools = agent.get_available_tools()
info = agent.get_tool_info("tool_name")

# History and state
agent.add_to_history({"role": "user", "content": "hi"})   # ONE dict, not (role, content)
history = agent.get_history(limit=None)
agent.clear_history()
agent.update_state(key="value")                           # **kwargs, NOT a dict
info = agent.get_agent_info()

# Persistence
agent.save_memory()
agent.save_chat()
agent.save_chat_history()
agent.load_chat("chat_id")
agent.load_run_state(path=None) # there is NO save_run_state(); run() persists it

# Statistics
stats = agent.get_memory_stats()
stats = agent.get_chat_stats()
count = agent.get_message_count()
tokens = agent.get_token_count()
cache = agent.get_cache_info()  # KV cache statistics

# Export / reset
config_json = agent.export_agent()   # Export full config to JSON
agent.reset()                        # Reset to initial state
agent.clear_conversation()
```

#### AgentBuilder (Fluent Interface)
```python
from yukta import AgentBuilder

agent = (
    AgentBuilder()
    .with_name("MyAgent")
    .with_default_prompt("You are a helpful assistant.")
    .with_tools_processor(ToolProcessor())
    .with_config(AgentConfig(log_level=logging.INFO))
    .with_id("optional-id")
    .with_llm_client(client)
    .with_memory(memory, enable_cache=True)
    .with_callbacks(AgentCallbackHandler())
    .with_permission_level("extended")
    .build()
)
```

#### create_agent (Quick Factory)
```python
from yukta import create_agent

agent = create_agent("MyAgent", "default", config=AgentConfig())
```

#### AgentConfig (full params)
```python
from yukta import AgentConfig
import logging

config = AgentConfig(
    temperature=0.7,
    verbose=False,
    timeout=300,
    log_level=logging.INFO,
    enable_logging=True,
    auto_save_chat=False,
    chat_save_dir=None,
    auto_save_chat_history=True,
    chat_history_dir=None,
    log_file=None,
    memory_log_level=logging.DEBUG,
    enable_memory_logging=True,
    memory_log_file=None,
    enable_parallel_tools=False,
    parallel_tool_workers=3,
    enable_serialize_audit=False,
    max_iter=10,                # Max tool-calling iterations (prevents endless loops)
)
```

#### AgentCallbackHandler (Lifecycle Hooks)
```python
from yukta import AgentCallbackHandler

class MyCallbacks(AgentCallbackHandler):
    def on_llm_start(self, agent, messages):
        print(f"LLM call starting with {len(messages)} messages")

    def on_llm_end(self, agent, response):
        print(f"LLM responded: {response.content[:50]}")

    def on_tool_start(self, agent, tool_name, arguments):
        print(f"Calling tool: {tool_name}")

    def on_tool_end(self, agent, tool_name, result):
        print(f"Tool {tool_name} returned")

    def on_iteration_end(self, agent, iteration, result):
        print(f"Iteration {iteration} complete")

    def on_run_end(self, agent, final_result):
        print("Agent run finished")

    def on_error(self, agent, error, context):
        print(f"Error: {error}")

agent = Agent(..., callbacks=MyCallbacks())
```

#### Continuation Handling (automatic)
When the LLM hits `max_tokens` mid-response (`finish_reason="length"`), yukta automatically continues:
- Up to 3 continuation attempts
- Tool calls during continuation are handled
- Token budget recalculated per continuation
- No manual handling needed — `agent.run()` handles this transparently

#### Permission Model
```python
# Agent permission levels
agent = Agent(..., permission_level="basic")    # Default - basic tool access
agent = Agent(..., permission_level="extended") # More tool types
agent = Agent(..., permission_level="admin")    # Full access

# Tool can require a minimum permission
tool = Tool(
    name="dangerous_tool",
    ...,
    required_permission="admin"  # Only admin agents can use this
)

# Validate
from yukta.api import validate_agent_permissions
validate_agent_permissions(agent, "tool-write", ecosystem)
can = can_agent_perform_action(agent, "delete-record", ecosystem)
```

---

### 2.2 Tools System

#### ToolType Enum
```python
from yukta import ToolType

ToolType.CUSTOM      # User-defined Python function
ToolType.BUILTIN     # Built-in yukta tools
ToolType.REMOTE_MCP  # HTTP-endpoint MCP tool
ToolType.MCP         # MCP protocol tool
```

#### ToolProcessor
```python
from yukta import ToolProcessor

processor = ToolProcessor(
    parallel=True,          # Enable parallel execution (ThreadPoolExecutor)
    num_parallel=3,         # Concurrent workers
    timeout_per_tool=30.0   # Timeout per tool call
)

processor.add_tool(tool)
processor.remove_tool("tool_name")
tool = processor.get_tool("tool_name")
tools = processor.list_tools()

# Tool groups
processor.create_tool_group("attack_tools", [tool1, tool2])
group = processor.get_tool_group("attack_tools")

# Execution
result = processor.execute_tool("tool_name", {"arg": "val"})         # Sync
result = await processor.execute_tool_async("tool_name", {"arg": "val"})  # Async

# Parallel execution (if parallel=True)
results = processor.execute_tools([
    {"name": "tool1", "arguments": {"arg": "val1"}},
    {"name": "tool2", "arguments": {"arg": "val2"}},
])

# MCP tools
processor.parse_mcp_tool(mcp_tool_data)
processor.load_mcp_tools([mcp_tool_data1, mcp_tool_data2])
result = processor.execute_mcp_tool_sync("mcp_tool", {"arg": "val"})

# Stats
stats = processor.get_parallel_execution_stats()   # Timing, speedup, etc.

# Format for LLM
tools_json = processor.format_for_llm()
```

#### Tool (Define Custom Tool)
```python
from yukta import Tool, ToolType, ToolParameter

tool = Tool(
    name="my_tool",
    description="Does something useful",
    tool_type=ToolType.CUSTOM,
    parameters=[
        ToolParameter(name="param1", type="string", required=True, description="First param"),
        ToolParameter(name="param2", type="integer", required=False, description="Optional", default=0),
        ToolParameter(name="mode", type="string", required=False, enum=["fast", "slow"]),
    ],
    function=my_function,
    trust_level="trusted",         # "trusted" or "sandbox" (subprocess isolation)
    required_permission="basic",   # Minimum permission level
)

tool.validate_args({"param1": "hello"})  # Validate before calling
tool.to_dict()                            # Serialize for LLM
```

#### Sandboxed Tool (untrusted execution)
```python
tool = Tool(
    name="untrusted_tool",
    ...,
    trust_level="sandbox"   # Executes in subprocess isolation via ToolSandbox
)
```

#### create_custom_tool (Quick Factory)
```python
from yukta import create_custom_tool

tool = create_custom_tool(
    name="weather",
    description="Get weather for a city",
    parameters=[
        {"name": "city", "type": "string", "required": True, "description": "City name"},
    ],
    function=get_weather_func
)
```

#### Remote MCP Tool (HTTP-based)
```python
from yukta.tools.mcp_tool import RemoteMCPTool

# HTTP-endpoint based tool (async and sync modes)
mcp_tool = RemoteMCPTool(
    name="remote_scanner",
    description="Remote scanning service",
    endpoint="http://scanner-service:8080/mcp",
    parameters=[...]
)
processor.add_tool(mcp_tool)
```

#### LLMClientFactory
```python
from yukta.core.Clients.llmclientfactory import LLMClientFactory

# Generic factory by type string
client = LLMClientFactory.create_client("vllm", model_name="my-model", base_url="http://...")

# Convenience helpers
client = LLMClientFactory.create_ollama(model_name="llama2")
client = LLMClientFactory.create_vllm(model_name="llama2", base_url="http://...")
client = LLMClientFactory.create_remote(model_name="gpt-4", base_url="...", api_key="...")
client = LLMClientFactory.create_huggingface(model_name="...", hf_token="...")
client = LLMClientFactory.create_sglang(model_name="...", base_url="...")
client = LLMClientFactory.create_lm_studio(model_name="...")
```

---

### 2.3 Memory System

#### Memory
```python
from yukta import create_memory, load_memory

memory = create_memory(
    system_prompt="You are a helpful assistant.",
    max_tokens=4096,           # Default
    session_id="optional-id"
)

memory.add_user_message("Hello")
memory.add_agent_message("Hi there", llm_response=response)  # Pass LLMResponse for cache tracking
memory.add_tool_message(tool_call_id, "tool result")          # Thread-safe

messages = memory.get_messages()
messages, valid = memory.get_kv_cached_messages()  # With cache validity flag
memory.save()
memory.clear()

stats = memory.get_stats()
cache_info = memory.get_llm_cache_info()   # KV cache statistics (tokens saved, hit rate)

# Load from disk
loaded = load_memory("session_id")
```

#### MemoryConfig
```python
from yukta import MemoryConfig
from yukta.core.storage import JSONFileStorage

config = MemoryConfig(
    max_tokens=4096,
    max_messages=None,         # Optional message count limit
    kv_cache_size=10,          # Sliding window for KV cache (default: 10)
    auto_save=True,
    storage_backend=JSONFileStorage("data/"),
    storage_dir="./memory/",
)
```

---

### 2.4 Chat System

#### Chat
```python
from yukta import Chat

chat = Chat(
    system_prompt="You are an assistant.",
    chat_id="optional-id",
    context_window=8192,   # Max tokens in context
    context_buffer=512,    # Buffer before trimming
)

# Add messages (correct role-specific methods)
chat.set_system_prompt("New prompt")
chat.add_user_message("Hello")                             # Returns Message
chat.add_agent_message("Hi", tool_calls=[...])             # Optional tool calls
chat.add_tool_message(tool_call_id, "tool result")         # Validates tool_call_id

# Auto-trims to fit context window (sliding window)
messages = chat.get_messages()

# Validation
valid = chat.validate_tool_call_id("call_123")  # O(1) lookup
orphans = chat.scan_orphaned_tool_references()  # Detect orphaned tool results

stats = chat.get_stats()
tokens = chat.get_token_count()
count = chat.get_message_count()
chat.clear_messages()
chat.save()
chat.load("chat_id")
```

#### ChatManager
```python
from yukta import ChatManager

manager = ChatManager()
chat = manager.create_chat("session-id")
chat = manager.load_chat("session-id")
manager.save_chat("session-id")
manager.save_chat_with_generated_filename(chat)  # Auto-name from first message
chats = manager.list_chats()
```

#### Message Factories
```python
from yukta.core.Chat.message import (
    system_message, user_message, agent_message, tool_message,
    Message, Role
)

msg = system_message("You are an assistant.")
msg = user_message("Hello")
msg = agent_message("Hi there", tool_calls=[...])
msg = tool_message(tool_call_id="call_123", content="result")

# Role enum
Role.SYSTEM, Role.USER, Role.ASSISTANT, Role.TOOL
```

#### LLMResponse
```python
from yukta.core.Chat.llm_response import LLMResponse

# Response attributes
response.content
response.tool_calls
response.finish_reason     # "stop", "length", "tool_calls"
response.usage             # Token counts
response.cached_tokens     # KV cache hits
response.incomplete        # True if cut off by max_tokens
response.continuation_count

# Methods
response.has_tool_calls()
response.has_cache_hit()
response.is_incomplete()
info = response.get_cache_info()     # {cached_tokens, cache_ratio, savings_pct}
status = response.get_completion_status()
d = response.to_dict()
```

---

## 3. Ecosystem API (yukta.api)

### 3.1 Loading Functions

```python
ecosystem = load_ecosystem("/path/to/ecosystem")

agent = load_agent("agent-id", "/path/to/ecosystem")
skill = load_skill("skill-name", "/path/to/ecosystem")
tool = load_tool("tool-name", "/path/to/ecosystem")
team = load_team("team-name", "/path/to/ecosystem")

all_agents = load_all_agents("/path/to/ecosystem")
all_tools = load_all_tools("/path/to/ecosystem")
all_skills = load_skills_from_index("/path/to/ecosystem")
all_teams = load_all_teams("/path/to/ecosystem")

agents = list_agents("/path/to/ecosystem")
tools = list_tools("/path/to/ecosystem")
skills = list_skills("/path/to/ecosystem")
teams = list_teams("/path/to/ecosystem")
```

### 3.2 Execution Functions

```python
from yukta.api import run_agent, build_and_run_agent, aggregate_results

result = run_agent(agent, "user message")

result = run_agent_with_task(agent, {
    "input": "What is the weather?",
    "context": "User is in New York",
    "reset": False
})

result = build_and_run_agent(
    agent_id="my-agent",
    ecosystem=ecosystem,
    llm_client=client,
    user_message="Hello"
)

# Combine results from multiple agents
combined = aggregate_results([result1, result2, result3])
# Returns: {total, successful, failed, responses, errors, all_tool_calls}

tool_result = run_tool("tool_name", "/path/to/ecosystem", {"param": "value"})
available = list_available_tools("/path/to/ecosystem")
```

### 3.3 Orchestration

`run_team()` automatically dispatches based on team structure:
- `HIERARCHICAL` → `LeaderCoordinator` (structured JSON brief/report rounds)
- `FLAT` / `DYNAMIC` → `GroupChatSession` (round-robin speaker selection)

```python
from yukta.api import GroupChatSession, LeaderCoordinator, run_team, SpeakerSelector

# Auto-dispatch (recommended)
result = run_team(team_data, ecosystem, llm_client, "task message", max_iterations=5)

# Flat team: round-robin group chat
session = GroupChatSession(team_data, ecosystem, llm_client)
result = session.run("Start the discussion", max_turns=10)
# result: {responses, speaker_history, tool_calls, iterations}

# Hierarchical team: leader assigns work, agents report back
coordinator = LeaderCoordinator(team_data, ecosystem, llm_client)
result = coordinator.run("Execute the red team assessment")
# Each round:
#   1. Leader outputs JSON: {round, assignments[], context, done, final_answer}
#   2. Assigned agents run in parallel (ThreadPoolExecutor)
#   3. Each agent outputs JSON: {agent_id, status, output, confidence}
#   4. Leader receives all reports, issues next round or sets done=true

# Manual speaker selection
next_speaker = SpeakerSelector.select_next(team_data, session)
```

### 3.4 Validation

```python
validate_ecosystem("/path/to/ecosystem")
validate_agent(agent_data, ecosystem)
validate_tool(tool_data)
validate_team(team_data)
validate_agent_permissions(agent, "tool-write", ecosystem)
validate_agent_level(agent_data)
validate_tool_access(agent_data, tool_data)
validate_skill_assignment(agent_data, skill_data)
```

### 3.5 Transformation

```python
yukta_agent = transform_agent(agent_data, llm_client)
processor = transform_tools_processor([tool_data1, tool_data2])
prompt = transform_agent_system_prompt(agent_data, skills=[skill1])
config = transform_agent_config(system_config)
config = transform_bootstrap(bootstrap_data)
```

### 3.6 Allocation

```python
skills = allocate_skills_for_task(agent, "write-code", ecosystem)
available = get_available_skills_for_agent(agent, ecosystem)
tools = get_agent_tools(agent, ecosystem)
can = can_agent_perform_action(agent, "delete-record", ecosystem)
```

### 3.7 Models / Enums

```python
from yukta.api import (
    AgentLevel, ToolType, TeamStructure,
    PermissionLevel, ApprovalStatus, HitlMode
)

# AgentLevel: JUNIOR, SENIOR, LEAD
# Has rank() method and comparison operators (<, >, ==)
level = AgentLevel.SENIOR
rank = level.rank()   # Numeric rank for comparison
is_lead = level >= AgentLevel.LEAD

# ToolType: CUSTOM, BUILTIN, REMOTE_MCP, MCP
# TeamStructure: HIERARCHICAL, FLAT, DYNAMIC
# PermissionLevel: BASIC, EXTENDED, ADMIN
# ApprovalStatus: PENDING, APPROVED, REJECTED, REVISION_REQUESTED
# HitlMode: OFF, EVERY_TURN, ON_APPROVAL
```

### 3.8 Data Classes

```python
from yukta.api import AgentData, ToolData, SkillData, TeamData, LeaderBrief, AgentReport

# AgentData fields
agent = AgentData(
    agent_id="scanner-01",
    role="Vulnerability Scanner",
    level=AgentLevel.SENIOR,
    skills=["recon", "vuln-scan"],
    tools=["nmap_tool", "nikto_tool"],
    permissions=["tool-use", "skill-read"],
    behaviors=["methodical", "thorough"],
    context="Security testing context",
    team_memberships=["red-team"],
    team_leads=[],
)

# LeaderBrief (hierarchical team - leader outputs this JSON)
brief = LeaderBrief(
    round=1,
    assignments=[{"agent_id": "scanner-01", "task": "scan ports on target"}],
    context="Phase 1 recon",
    done=False,
    final_answer=None
)

# AgentReport (hierarchical team - agent outputs this JSON)
report = AgentReport(
    agent_id="scanner-01",
    status="completed",
    output="Found open ports: 22, 80, 443",
    confidence=0.95
)
```

---

## 4. LLM Clients

All clients support: session pooling, streaming (SSE), tool calling (OpenAI-compatible format), `temperature`, `max_tokens`.

```python
from yukta.core.Clients.ollama_client import OllamaClient
from yukta.core.Clients.lmstudio_client import LMStudioClient
from yukta.core.Clients.sglang_client import SGLangClient
from yukta.core.Clients.vllm_client import VLLMClient
from yukta.core.Clients.hf_client import HuggingFaceClient
from yukta.core.Clients.remote_client import RemoteEndpointClient  # OpenAI-compatible

# Ollama (local)
client = OllamaClient(
    model_name="llama2",
    base_url="http://localhost:11434",
    temperature=0.7
)
info = client.get_model_info()
ctx = client.get_context_window()

# LM Studio
client = LMStudioClient(model_name="llama2", base_url="http://localhost:1234")

# SGLang
client = SGLangClient(model_name="llama2", base_url="http://localhost:30000")

# vLLM (GPU inference server)
client = VLLMClient(model_name="my-model", base_url="http://192.168.200.46:11448")

# NO embed() / rerank() on any client. Every client exposes exactly
# generate(), get_model_info(), get_context_window(). For embeddings, call the
# server's /v1/embeddings endpoint yourself (see 4.1).

# HuggingFace
client = HuggingFaceClient(model_name="meta-llama/Llama-2-7b-hf", hf_token="hf_...")

# Remote OpenAI-compatible endpoint
client = RemoteEndpointClient(
    model_name="gpt-4",
    base_url="https://api.openai.com/v1",
    api_key="sk-..."   # Optional for local/private endpoints
)

agent.set_llm_client(client)
```

### 4.1 Generation kwargs, JSON output, conversation lifetime, embeddings

Not obvious from the class docs, and load-bearing for most pipelines.

**`llm_kwargs` reaches the server unfiltered.** `_generate_params`
(`core/Clients/base_client.py:171`) merges call-time kwargs over the
constructor config with **no whitelist**, and the client builds
`{model, messages, **gen_params}`. So any OpenAI-compatible field works, even
though no client declares it:

```python
result = agent.run(
    chunk_text,
    llm_kwargs={                       # forwarded to EVERY generate() this turn
        "temperature": 0.0,
        "seed": 7,
        "response_format": {           # vLLM / SGLang guided decoding
            "type": "json_schema",
            "json_schema": {"name": "out", "schema": MY_SCHEMA, "strict": True},
        },
    },
)
```

This is the only way to force a parseable shape — yukta has no
structured-output helper (`grep -r response_format yukta/` → nothing).

**Conversation lifetime is per-call, not per-agent.**

```python
agent.run(msg)                            # appends to history — agent is STATEFUL
agent.run(msg, reset_conversation=True)   # wipes history first — effectively stateless
agent.clear_conversation()                # explicit wipe between phases
```

An agent reused across a loop accumulates every turn, so pass
`reset_conversation=True` for per-item calls that must not see prior items.

**Embeddings are not in yukta.** No client has `embed()`; call the server:

```python
import requests
vecs = requests.post(f"{base_url}/v1/embeddings",
                     json={"model": emb_model, "input": texts}).json()
vecs = [d["embedding"] for d in vecs["data"]]
```

### Custom LLM Client
```python
from yukta.core.Clients.base_client import BaseLLMClient
from yukta.core.Chat.llm_response import LLMResponse

class MyClient(BaseLLMClient):
    def generate(self, messages, tools=None, stream=False, **kwargs) -> LLMResponse:
        # Call your LLM backend
        return LLMResponse(content="...", tool_calls=[], finish_reason="stop")

    def get_model_name(self) -> str:
        return "my-model"

    def get_context_window(self) -> int:  # Optional
        return 32768
```

---

## 5. Ecosystem YAML Format

### `agents/<name>.yaml`
```yaml
agent_id: scanner-01
role: "Vulnerability Scanner"
level: senior                     # junior | senior | lead
skills: [recon-skill, vuln-skill]
tools: [nmap_tool, nikto_tool]
permissions: [tool-use, skill-read, agent-write]
behaviors: [methodical, thorough]
context: "Performs automated vulnerability scanning"
team_memberships: [red-team]
team_leads: []
version: "1.0"
metadata: {}
```

### `tools/<name>.yaml`
```yaml
tool_id: nmap_tool
description: "Run nmap port scan on a target"
tool_type: custom                 # custom | builtin | remote_mcp
returns: "JSON port scan results"
version: "1.0"
function_path: "tools.nmap:run_nmap_scan"  # module:function for custom tools
parameters:
  - name: target
    type: string
    description: "Target host or IP"
    required: true
  - name: ports
    type: string
    description: "Port range e.g. 1-1000"
    required: false
    default: "1-1000"
  - name: scan_type
    type: string
    required: false
    enum: [fast, full, stealth]
metadata: {}
```

### `skills/<skill_id>/SKILL.md`
```yaml
---
name: recon-skill
description: "Performs network reconnaissance on a target"
version: "1.0"
category: process    # process | implementation | team | meta | bootstrap
metadata: {}
---

# Recon Skill

Instructions for the agent go here in Markdown...
```

### `teams/<name>.yaml`
```yaml
team_id: red-team
structure: hierarchical           # hierarchical | flat | dynamic
leader_id: lead-agent-01
members: [scanner-01, exploit-01, reporter-01]
context: "Automated red team for security testing"
hitl_mode: off                    # off | every_turn | on_approval
version: "1.0"
metadata: {}
```

### `config/main.yaml`
```yaml
system:
  app_name: "My Pipeline"
  version: "1.0"
```

### `bootstrap/using-yukta.yaml`
```yaml
bootstrap_skill: startup-skill
initial_agent: coordinator-agent
initial_context: "Start the pipeline"
```

---

## 6. Pipeline Patterns

### Pattern 1: Sequential Pipeline
```python
result_a = run_agent(agent_a, "initial task")
result_b = run_agent(agent_b, f"Based on: {result_a['response']}")
result_c = run_agent(agent_c, f"Based on: {result_b['response']}")
```

### Pattern 2: Parallel Pipeline
```python
from concurrent.futures import ThreadPoolExecutor

with ThreadPoolExecutor(max_workers=3) as executor:
    futures = [executor.submit(run_agent, a, message) for a in agents]
    results = [f.result() for f in futures]

combined = aggregate_results(results)
```

### Pattern 3: Hierarchical Team (Leader + Workers)
```python
from yukta.api import run_team, load_team, load_ecosystem

ecosystem = load_ecosystem("/path/to/ecosystem")
team = load_team("red-team", "/path/to/ecosystem")

# Leader coordinates via JSON briefs; workers report back
# run_team auto-selects LeaderCoordinator for hierarchical structure
result = run_team(team, ecosystem, llm_client, "Perform red team assessment", max_iterations=10)
```

### Pattern 4: Flat Team (Group Chat)
```python
from yukta.api import GroupChatSession

session = GroupChatSession(team_data, ecosystem, llm_client)
result = session.run("Discuss the vulnerability findings", max_turns=10)
# result: {responses, speaker_history, tool_calls, iterations}
```

### Pattern 5: Parallel Tool Execution
```python
processor = ToolProcessor(parallel=True, num_parallel=5, timeout_per_tool=30.0)
processor.add_tool(nmap_tool)
processor.add_tool(nikto_tool)
processor.add_tool(dirb_tool)

results = processor.execute_tools([
    {"name": "nmap_tool", "arguments": {"target": "192.168.1.1"}},
    {"name": "nikto_tool", "arguments": {"target": "192.168.1.1"}},
    {"name": "dirb_tool",  "arguments": {"target": "http://192.168.1.1"}},
])
# All three run concurrently
```

### Pattern 6: Conditional Routing
```python
result = run_agent(classifier_agent, user_input)

if "critical" in result["response"].lower():
    final = run_agent(exploit_agent, user_input)
elif "medium" in result["response"].lower():
    final = run_agent(analysis_agent, user_input)
else:
    final = run_agent(report_agent, user_input)
```

### Pattern 7: Multi-Stage Pipeline
```python
# Plan → Execute → Validate → Report
plan = run_agent(planner, f"Plan: {task}")
execution_results = []
for step in parse_steps(plan["response"]):
    result = run_agent(executor, f"Execute: {step}")
    execution_results.append(result)

validation = run_agent(validator, f"Validate: {execution_results}")

while not is_valid(validation):
    fix = run_agent(fixer, validation["response"])
    validation = run_agent(validator, fix["response"])

report = run_agent(reporter, f"Report: {validation}")
```

### Pattern 8: Memory-Connected Pipeline
```python
memory = create_memory("Pipeline context", max_tokens=4096)

agent_a.set_memory(memory)
agent_b.set_memory(memory)
agent_c.set_memory(memory)

# Each agent sees all previous conversation
result_a = agent_a.run("Scan the target")
result_b = agent_b.run("Analyze scan results")   # Sees agent_a's work
result_c = agent_c.run("Generate report")        # Sees everything
```

### Pattern 9: Hybrid (Multi-Stage + Team + Parallel Tools)
```python
# Stage 1: Parallel recon tools
processor = ToolProcessor(parallel=True, num_parallel=4)
recon_results = processor.execute_tools([...])

# Stage 2: Team analysis (hierarchical)
analysis = run_team(analysis_team, ecosystem, client, str(recon_results))

# Stage 3: Sequential exploit + validate
exploit = run_agent(exploit_agent, analysis["response"])
report  = run_agent(report_agent, exploit["response"])
```

---

## 7. Decision Guide

### What pattern to use?

| Need | Pattern |
|------|---------|
| Multi-step reasoning, each step depends on previous | Sequential |
| Same task to multiple agents simultaneously | Parallel |
| Leader assigns tasks, workers report | Hierarchical Team |
| Agents collaborating freely | Flat Team (GroupChat) |
| Fast data fetching, API calls | Parallel Tool Execution |
| Routing based on output type/severity | Conditional |
| Distinct phases (plan, execute, validate) | Multi-Stage |
| Shared context across all pipeline stages | Memory-Connected |
| Complex real-world workflow | Hybrid |

### What component to use?

| Need | Component |
|------|-----------|
| Single agent with custom behavior | `Agent` or `AgentBuilder` |
| Quick simple agent | `create_agent()` |
| Lifecycle hooks into agent | `AgentCallbackHandler` |
| Reusable function attached to agent | `Tool` / `ToolProcessor` |
| Concurrent tool execution | `ToolProcessor(parallel=True)` |
| Untrusted/sandboxed tool | `Tool(trust_level="sandbox")` |
| HTTP/MCP remote tool | `RemoteMCPTool` |
| Conversation history/context | `Memory` |
| Multiple chat sessions | `ChatManager` |
| Load agents from YAML | `load_agent()` / `load_ecosystem()` |
| Run agent and get result | `run_agent()` |
| Leader-worker team | `LeaderCoordinator` / `run_team()` |
| Peer group chat team | `GroupChatSession` / `run_team()` |
| Combine multiple results | `aggregate_results()` |
| Dynamic skill recommendation | `allocate_skills_for_task()` |
| Define ecosystem in Python (no YAML) | `EcosystemBuilder` / `ToolBuilder` / `AgentSpecBuilder` |
| Auto-design a team from task description | `design_team()` → `TeamDesign` |
| Isolate agent cwd/env per turn | `ExecutionContext` / `ExecutionContextConfig` |
| Event-driven agent coordination | `RuntimeOrchestrator` / `Signal` |
| Track and query team run history | `RunRegistry` / `TeamRunRecord` |
| Inspect tool usage across all agents | `get_activity_log()` / `ActivityLog` |
| Get embeddings | not in yukta — POST `/v1/embeddings` directly (4.1) |
| Force JSON-shaped output | `llm_kwargs={"response_format": ...}` (4.1) |

---

## 8. Error Handling

```python
from yukta.api.exceptions import (
    ToolNotFoundError, EcosystemError,
    ValidationError, TransformationError
)

try:
    result = run_agent(agent, message)
except ToolNotFoundError as e:
    tool = load_tool(tool_name, ecosystem_path)
except EcosystemError as e:
    validate_ecosystem(ecosystem_path)
except ValidationError as e:
    validate_agent(agent_data, ecosystem)
except Exception as e:
    logger.error(f"Pipeline failed: {e}")
```

---

## 9. Logging

```python
from yukta import setup_logging
from yukta.api import get_logger, log_event, generate_event_banner

setup_logging(level=logging.INFO, use_colors=True)

logger = get_logger("my_component")
logger.info("Starting pipeline")

log_event("pipeline_start", {"agent": "A", "task": "analyze"})

banner = generate_event_banner("SCAN COMPLETE", {"target": "192.168.1.1", "vulns": 3})
print(banner)
```

---

## 10. Instrumentation / Tracing

```python
from yukta.instrumentation.decorators import trace_yukta
from yukta.instrumentation.setup import init_tracing   # NOT tracer.setup_tracer
from openinference.semconv.trace import OpenInferenceSpanKindValues

init_tracing(endpoint="http://localhost:6006/v1/traces", project_name="yukta")

# trace_yukta is a decorator FACTORY — the kind argument is required
@trace_yukta(OpenInferenceSpanKindValues.CHAIN)
def my_pipeline_step(agent, message):
    return agent.run(message)

# Spans automatically capture:
# - Agent info (name, id, level)
# - LLM calls (model, tokens, cache hits)
# - Tool calls (name, args, result)
# - Token budget per turn
# - Continuation attempts
```

---

## 11. Compiler / Index

```python
from yukta.api import compile_ecosystem, generate_index

# Validate and prepare ecosystem (run before production use)
compile_ecosystem("/path/to/ecosystem")

# Generate searchable index for fast lookups
generate_index("/path/to/ecosystem")
```

---

## 12. Common Recipes

### Minimal Agent
```python
from yukta import create_agent
from yukta.core.Clients.vllm_client import VLLMClient

client = VLLMClient(model_name="aeon-qwen3.6-27b", base_url="http://192.168.200.46:11448")
agent = create_agent("MyAgent", "You are a helpful assistant.")
agent.set_llm_client(client)
result = agent.run("Hello")
print(result["response"])
```

### Agent with Parallel Tools
```python
from yukta import AgentBuilder, create_custom_tool, ToolProcessor

processor = ToolProcessor(parallel=True, num_parallel=4)
processor.add_tool(create_custom_tool("tool1", "desc", [...], func1))
processor.add_tool(create_custom_tool("tool2", "desc", [...], func2))

agent = (
    AgentBuilder()
    .with_name("ToolAgent")
    .with_default_prompt("Use tools to answer questions.")
    .with_tools_processor(processor)
    .with_llm_client(client)
    .build()
)
```

### Pipeline with Retry
```python
def run_with_retry(agent, message, max_retries=3):
    for attempt in range(max_retries):
        try:
            result = run_agent(agent, message)
            if result.get("success"):
                return result
        except Exception as e:
            if attempt == max_retries - 1:
                raise
            logger.warning(f"Retry {attempt + 1}: {e}")
    return {"success": False, "error": "Max retries"}
```

---

---

## 13. Ecosystem Builders (Fluent Python API)

Define a full ecosystem in Python instead of hand-authoring YAML files. Validates eagerly (fail-fast) and writes the standard directory layout so `load_ecosystem()` + `run_team()` work unchanged.

```python
from yukta.api import EcosystemBuilder, ToolBuilder, AgentSpecBuilder, TeamSpecBuilder, SkillBuilder

def add(a: int, b: int) -> int:
    return a + b

eco = (
    EcosystemBuilder("calc-eco")
    # --- Tools ---
    .add_tool(
        ToolBuilder("adder", "Add two integers")
        .from_function(add)          # Derives function_path + params from signature
    )
    .add_tool(
        ToolBuilder("search", "Search the web")
        .param("query", type="string", required=True, description="Search query")
        .param("top_n", type="integer", required=False, default=5)
        .returns("JSON search results")
        .function_path("mytools.search:run_search")
    )
    # --- Agents ---
    .add_agent(AgentSpecBuilder("lead", "Coordinator", level="lead"))
    .add_agent(AgentSpecBuilder("worker", "Calculator", level="junior", tools=["adder"]))
    # --- Teams ---
    .add_team(
        TeamSpecBuilder("calc-team", "Calc Team",
                        leader_id="lead",
                        members=["lead", "worker"],
                        structure="hierarchical")
    )
    # --- Skills ---
    .add_skill(
        SkillBuilder("analyze", "Analyze data")
        .body("# Analyze Skill\nInstructions go here...")
    )
    .validate()           # Runs validate_ecosystem() — raises on schema errors
)

eco.save("./calc-eco")             # Write full YAML tree + skills-box/index.yaml
ecosystem = eco.save_and_load("./calc-eco")   # Save then load into a runtime dict
```

### ToolBuilder chaining
```python
tb = (
    ToolBuilder("my_tool", "Does something")
    .description("Updated description")
    .param("arg1", type="string", required=True)
    .param("mode", type="string", enum=["fast", "slow"])
    .returns("JSON result")
    .tool_type("custom")            # "custom" | "builtin" | "remote_mcp"
    .function_path("mymod:my_fn")
    .from_function(my_fn)           # Overrides function_path + infers params
)
```

### AgentSpecBuilder chaining
```python
ab = (
    AgentSpecBuilder("agent-id", "Role Name", level="senior")
    .skills(["skill-a", "skill-b"])
    .tools(["tool-x"])
    .permissions(["tool-use", "skill-read"])
    .behaviors(["methodical"])
    .context("Agent context string")
)
```

---

## 14. Auto Team Designer

Generate a `TeamData` + agent roster from a plain-English task description — no YAML authoring needed.

```python
from yukta.api.designer import design_team, TeamDesign

# Rule-based (no LLM required — useful for tests/prototypes)
design: TeamDesign = design_team("Perform a full security assessment of a web app")

# LLM-powered (richer, task-specific roles)
design: TeamDesign = design_team(
    "Build a data pipeline that fetches, cleans, and visualises sales data",
    llm_client=client,
)

# Inspect the design
print(design.task)           # Original task string
print(design.rationale)      # Why this team structure was chosen
print(design.team)           # TeamData
print(design.agents)         # List[AgentData]

# Convert to a minimal ecosystem dict usable by run_team()
ecosystem_fragment = design.to_ecosystem_fragment()
result = run_team(design.team, ecosystem_fragment, client, design.task)
```

---

## 15. ExecutionContext (Per-Agent Scoped Execution)

Attach an isolated working directory, environment variable overrides, and resource hints to a specific agent turn.

```python
from yukta.api.execution_context import ExecutionContext, ExecutionContextConfig

cfg = ExecutionContextConfig(
    working_dir="/tmp/agent_workspace",
    env_overrides={
        "TARGET_HOST": "192.168.1.100",
        "SECRET_KEY": None,           # None = delete the var from env
    },
    timeout_seconds=120.0,
    max_memory_mb=512,
)

ctx = ExecutionContext(cfg)

with ctx.scope():
    # cwd is now /tmp/agent_workspace, env vars patched
    result = agent.run("Scan the target")
# cwd and env restored after the block

# Attach via AgentData metadata (declarative)
agent_data.metadata["exec_ctx"] = cfg.to_dict()
cfg2 = ExecutionContextConfig.from_dict(agent_data.metadata["exec_ctx"])
```

---

## 16. RuntimeOrchestrator (Push-Based Signals)

Route named signals between agents or external producers using an asyncio event loop in a background thread.

```python
from yukta.api.runtime_orchestrator import RuntimeOrchestrator, Signal

orch = RuntimeOrchestrator()

# Register handlers (sync or async)
def on_task_ready(signal: Signal):
    print(f"Task received: {signal.payload}")

async def on_alert(signal: Signal):
    await notify_team(signal.payload)

orch.register_handler("task_ready", on_task_ready)
orch.register_handler("alert", on_alert)

# Use as context manager
with orch:
    # Push signals from any thread
    orch.push(Signal(name="task_ready", payload={"task": "scan target"}, source="coordinator"))
    orch.push(Signal(name="alert", payload="high severity finding", source="scanner-01"))

# Signal dataclass fields
sig = Signal(
    name="event_name",
    payload={"key": "value"},   # Any serialisable value
    source="agent_id",          # Optional producer agent_id
)
sig.signal_id   # Auto-generated short hex id
sig.timestamp   # ISO-8601 string
sig.to_dict()
```

---

## 17. RunRegistry (Team Run Observability)

Process-global in-memory registry that records every team run for observability and replay.

```python
from yukta.api.run_registry import RunRegistry, TeamRunRecord

registry = RunRegistry()   # Or use the singleton from orchestrators

# Track a run
run_id = registry.start_run(team_id="red-team", task="Assess target app")

# ... run executes ...

registry.finish_run(run_id, status="success", final_answer="...", rounds=5, tokens_spent=12400)

# Query
record: TeamRunRecord = registry.get(run_id)      # not get_run()
all_records = registry.all()                      # not list_runs()
successful = registry.query(status="success")     # not list_runs(...)
team_runs = registry.query(team_id="red-team")
exported = registry.export()

# TeamRunRecord fields
record.run_id
record.team_id
record.task
record.status          # "running" | "success" | "failed" | "budget_exhausted" | "max_rounds_exceeded"
record.started_at      # ISO-8601
record.ended_at        # ISO-8601 or None if still running
record.rounds          # Number of coordinator rounds
record.final_answer
record.tokens_spent
record.error           # Set if status="failed"
record.is_complete()   # True if ended_at is set
record.duration_seconds()
record.to_dict()
```

---

## 18. ActivityLog (Cross-Agent Tool Tracing)

Process-global append-only log of every tool execution across all agents — queryable without touching individual agent state.

```python
from yukta import get_activity_log, reset_activity_log, ActivityLog, ActivityEntry

log = get_activity_log()   # Global singleton

# Agents record automatically; manual recording also possible
log.record(
    agent_id="scanner-01",
    tool_name="nmap_tool",
    success=True,
    duration_ms=342.5,
    session_id="session-abc",
)

# Query
all_entries = log.query()
agent_entries = log.query(agent_id="scanner-01")
failed = log.query(success=False)
tool_entries = log.query(tool_name="nmap_tool")

# ActivityEntry fields
entry.agent_id
entry.tool_name
entry.success
entry.duration_ms
entry.timestamp       # ISO-8601
entry.session_id
entry.error           # Set if success=False
entry.to_dict()

# Export / reset
data = log.export()   # List[Dict]
reset_activity_log()  # Clears the global log
```

---

## 19. AgentLifecycleState

Precise runtime state enum exposed on `Agent` instances.

```python
from yukta.core.lifecycle import AgentLifecycleState

# States and valid transitions:
# IDLE → PROCESSING  (run() called)
# PROCESSING → WAITING_TOOL  (tool call issued)
# WAITING_TOOL → PROCESSING  (tool result received)
# PROCESSING → DONE  (run completed)
# PROCESSING → FAILED  (error or max_iter)
# WAITING_TOOL → FAILED  (tool error aborts run)
# any → CANCELLED  (external cancellation)

AgentLifecycleState.IDLE
AgentLifecycleState.PROCESSING
AgentLifecycleState.WAITING_TOOL
AgentLifecycleState.DONE
AgentLifecycleState.FAILED
AgentLifecycleState.CANCELLED

# Access on an agent
state = agent.lifecycle_state   # Returns AgentLifecycleState
```

---

## Summary

Yukta v2.1.0 building blocks:

- **Agents**: Execute tasks with LLM, tool-calling loop, auto-continuation, KV cache
- **Tools**: Custom, built-in, sandboxed, remote MCP — sync and async
- **Memory**: Shared context with overflow handling and cache tracking
- **Chat**: Sliding-window context management with orphan detection
- **Ecosystem**: Load agents/tools/skills/teams from YAML + SKILL.md
- **Builders**: Define full ecosystems in Python with fluent API (EcosystemBuilder)
- **Designer**: Auto-generate team + agent roster from a task description (design_team)
- **Orchestration**: Hierarchical (LeaderCoordinator) or flat (GroupChatSession) teams
- **Callbacks**: Full lifecycle hooks at every agent/tool/LLM event
- **Tracing**: OpenInference/Phoenix integration via @trace_yukta
- **API**: High-level run_agent, run_team, build_and_run_agent
- **Signals**: Push-based event routing between agents (RuntimeOrchestrator)
- **Observability**: RunRegistry for team run tracking, ActivityLog for tool tracing
- **Clients**: generate() only — no embed/rerank; JSON output via llm_kwargs (4.1)

Any pipeline is possible by combining these patterns.
