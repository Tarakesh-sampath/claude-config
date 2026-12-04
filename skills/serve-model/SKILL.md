---
name: serve-model
description: Serve a model checkpoint with the repository's vLLM or SGLang Docker Compose service, verify the OpenAI-compatible endpoint, and hand it over. Use for "serve", "host", "load the checkpoint", "start or stop the container", "switch the checkpoint", "endpoint not reachable", and export or merge of a checkpoint for serving. Operate on the named service only.
---

# serve-model — checkpoint to verified endpoint

## Resolve the target
Before any change, find: the source checkpoint and whether it needs the
repository's merge/export step; the backend, Compose file, service, container
name, host port, served model name, context length, dtype, and chat template;
the running containers and GPU memory use.

The explicit request wins, then the repository's existing Compose setup. Never
replace vLLM with SGLang or the reverse.

## Settings
Use bf16 and the repository's known-good settings by default. Ask before you
change dtype or quantization (for example fp8), thinking mode, context length,
or `torch.compile`.

## Preserve service scope
- Never `docker compose down` to operate on one model.
- Do not stop, recreate, or rename unrelated services.
- Start only the named service: `docker compose -f <file> up -d --no-deps <service>`.
- Stop only the named container, only when asked.
- Each checkpoint gets a stable service name, container name, host port, and
  served model name. Check that the ports and names are free.
- A request to prepare Compose definitions does not authorize starting them.

## Prepare the checkpoint
Reuse the repository's export or adapter-merge script. Never modify the source
checkpoint in place. Confirm the output has the config, weights, tokenizer
files, and chat template. Do not merge adapters only because serving is
requested; first check whether the backend can load the checkpoint directly.

## Compose requirements
Use the repository's known-good service as the template. Keep the NVIDIA
runtime, `ipc: host`, memlock/stack limits, explicit GPU reservation,
read-only checkpoint and cache mounts, and `HF_HOME=/hf-cache`.
- vLLM image: `vllm/vllm-openai:gemma4-unified`.
- SGLang: keep the image and deterministic-attention settings that the
  repository pins; do not translate vLLM flags mechanically.
- Gemma4 vLLM services can need
  `--hf-overrides={"architectures":["Gemma4ForCausalLM"]}`.
- Some older IFT exports have a broken `k_norm`; use the owning repository's
  patch script only after you confirm that checkpoint needs it.
- Check `nvidia-smi` before choosing memory fractions. Do not assume that
  several full-size services fit together.

## Verify
Follow the container logs in the background and wait for `/v1/models`. Then:
1. show the endpoint and the served model name from `/v1/models`;
2. send one real chat or completion request that matches the template;
3. report the response, container state, and GPU memory;
4. if unreachable: check port binding, container logs, model registration,
   and health from the host and from inside the container before any config
   change.
Do not say the model is available until the request succeeds.

## Hand over
Endpoint URL, served model name, where the API key lives (file and variable
name — never print the key), container name, GPU memory. Benchmarks are not
part of this skill; use `model-eval` when Tarakesh asks.

## Learned
<!-- Dated one-line additions, added after Tarakesh's OK. Split the skill when this grows. -->
