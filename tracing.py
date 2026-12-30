
import time

# Stores execution logs for the current workflow.
logs = []


def reset_traces():
    """Clear previous workflow traces."""
    logs.clear()
    print("[TRACE] Previous execution logs cleared.")


def trace_agent(agent_name, function, *args):
    """Run a function and record status, duration, and errors."""

    start_time = time.perf_counter()
    status = "FAILED"
    error_message = None

    print(f"[TRACE] Starting: {agent_name}")

    try:
        result = function(*args)
        status = "SUCCESS"
        return result

    except Exception as error:
        error_message = type(error).__name__
        print(f"[TRACE ERROR] {agent_name}: {error_message}")
        raise

    finally:
        duration = round(time.perf_counter() - start_time, 3)

        log_entry = {
            "agent": agent_name,
            "status": status,
            "duration": duration,
            "error": error_message
        }

        logs.append(log_entry)

        print(
            f"[TRACE] {agent_name} finished "
            f"| Status: {status} "
            f"| Duration: {duration}s"
        )


def show_traces():
    """Display execution traces."""

    print("\n--- Execution Traces ---")

    for log in logs:
        print(log)
