# Customer Support AI

This project is a small customer-support workflow. It classifies a message,
chooses a workflow, and returns a reply along with the policy information used.

## Follow one message through the project

Start with `python main.py`. The example message is passed to
`agents/supervisor.py`, which coordinates the rest of the workflow:

1. **Check the input.** Empty messages are rejected. `guards.py` checks for
   several common prompt-injection phrases before an LLM is called.
2. **Classify the issue.** `agents/triage_agent.py` asks the model to choose a
   category. `schemas.py` validates that the category is one of the allowed
   values.
3. **Choose the workflow.** The supervisor uses `ROUTING_MAP`:
   - **Order Status:** find an `ORD` number in the message, then look it up in
     `tools/order_tool.py`.
   - **Other categories:** search the return policy, draft a reply, and check
     the reply against the policy.
4. **Request a human review when needed.** Damaged-product requests are added
   to `data/approval_queue.json` by `approval.py`.
5. **Record the steps.** `tracing.py` records the duration and result status of
   the agent calls and prints the trace at the end.

The shared model calls live in `llm.py`. Policy lookup lives in
`agents/knowledge_agent.py`: it splits `knowledge_base/returns_policy.txt`
into paragraphs, then combines keyword similarity and semantic similarity to
choose relevant paragraphs. `agents/reply_writer_agent.py` sends the selected
policy text to the model when asking it to draft a reply.

## Other files

- `pii.py` contains functions to mask and restore email addresses and phone
  numbers. These functions are **not currently called by the supervisor**.
- `eval.py` runs a few classification and policy-retrieval examples. It makes
  model calls, so it needs the same setup as the main app.
- `test_*.py` files are small runnable examples for approval, guards, PII, and
  structured model responses. They print results rather than forming a full
  automated test suite.

## Run it

1. Set `GROQ_API_KEY` in a local `.env` file. Do not commit the key.
2. Install the project dependencies in a Python environment.
3. From this folder, run:

   ```powershell
   python main.py
   ```

The first policy-agent import may take longer because it loads the sentence
embedding model. Order-status examples use the small in-memory order list in
`tools/order_tool.py`, not a live order system.
