import json
import os
import platform
import sys

ALLOWED_ENV_KEYS = ("VIRTUAL_ENV", "CONDA_DEFAULT_ENV")


def build_environment_report(
    input_sizes=(1, 5, 10),
    env=None,
):
    """Return safe environment metadata and bounded input-scale operation counts."""
    source_env = os.environ if env is None else env
    filtered_env = {
        key: source_env[key]
        for key in ALLOWED_ENV_KEYS
        if key in source_env and source_env[key]
    }

    scale_runs = []
    total_operations = 0

    for size in input_sizes:
        if size < 0 or size > 100:
            raise ValueError(f"Input size {size} out of bounded range [0, 100]")
        # Deterministic field-inspection operations per bounded input batch
        items = [f"pkg_{i}" for i in range(size)]
        ops = len(items) * 2
        total_operations += ops
        scale_runs.append(
            {
                "input_size": size,
                "inspected_items": len(items),
                "operation_count": ops,
            }
        )

    return {
        "executable": sys.executable,
        "version": platform.python_version(),
        "system": platform.system(),
        "virtual_env_active": bool(filtered_env),
        "allowed_env": filtered_env,
        "scale_experiment": {
            "bounded_sizes": list(input_sizes),
            "runs": scale_runs,
            "total_operations": total_operations,
        },
    }


def render_report_json(input_sizes=(1, 5, 10), env=None):
    report = build_environment_report(input_sizes=input_sizes, env=env)
    return json.dumps(report, indent=2, sort_keys=True)


if __name__ == "__main__":
    print(render_report_json())