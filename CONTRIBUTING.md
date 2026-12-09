# Contributing to TurbineHealth Monitor

TurbineHealth Monitor is a transparent dashboard for historical synthetic sensor readings and configurable threshold alerts. It is a monitoring demonstration, not an ML predictor, remaining-useful-life estimator, or manufacturer-certified system.

## Development workflow

Use Python 3.11 or 3.12, install the development dependencies with `python -m pip install -r requirements-dev.txt`, and run `python -m pytest`. Run the Streamlit app with `python -m streamlit run streamlit_app.py` when checking UI behavior. Keep reusable monitoring logic under `src/` and presentation code in the app layer.

Use focused branches and conventional commits, such as `fix(alerts): preserve timestamp ordering`, `test(thresholds): cover inclusive upper bound`, and `docs(data): clarify historical sample date`.

## Monitoring contract

- Preserve the units and inclusive boundary semantics for each sensor threshold.
- Treat missing, NaN, infinite, negative, and implausible readings explicitly.
- Keep the aggregate turbine state consistent with the worst applicable sensor state.
- Make alert text explain the threshold or data-quality condition.
- Do not infer a confirmed equipment fault from a threshold alert alone.
- The latest sample timestamp is a recorded-data timestamp, not evidence of live equipment health.

Use synthetic fixtures. Demonstration thresholds are not OEM specifications. Do not commit real turbine telemetry, credentials, or proprietary operating limits.

## Pull requests

Use the PR template and include the sensor, boundary, and configuration cases affected, exact tests run, and any unavailable CI checks. Update the schema and alert-interpretation documentation when the meaning of a reading or alert changes.