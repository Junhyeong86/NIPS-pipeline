# OpenRouter restart preparation

The Mini PC loop was intentionally stopped for operator-requested recovery. The failed-request recording was stopped and preserved. Six completed films remain unchanged. A fresh recommendation was generated using the committed repeat-allocation guidance. The old cache, checkpoint, observations and log are retained under before/. receipt.json identifies the failed old request and the new unsubmitted request.

Operator manages OT-2, refill, volume accounting and physical readiness. No OT-2 read, write or launch was performed by this preparation script. Confirm that the failed attempt's background coupon/blank-test handling is reconciled before restarting physical work.

When ready, from C:/Users/opentrons/Documents/Auto-Membranes run:

    uv run --locked --no-sync python src/pipeline/run_loop.py

Starting the loop reuses the new saved recommendation and submits the prepared NEW request ID. It does not re-run compression analysis or request another recommendation for run10. Do not run a separate copy concurrently or reuse the old failed request ID. Nemotron supervision should treat the stopped loop as an intentional operator recovery, not restart or resubmit it automatically.
