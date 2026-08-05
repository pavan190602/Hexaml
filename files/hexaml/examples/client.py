"""Tiny test client for a deployed HexaML model.

After a pipeline run completes, HexaML generates a model server in
backend/artifacts/<run_id>/deploy/. Start it (see SETUP.md), then:

    python examples/client.py predict_requests/house.json
    python examples/client.py predict_requests/churn_customer.json --url http://localhost:8080

It sends the example records to the model and prints the predictions.
"""
import argparse, json, sys
import urllib.request


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("request_file", help="one of the JSON files in examples/predict_requests/")
    ap.add_argument("--url", default="http://localhost:8080", help="where the model server is running")
    args = ap.parse_args()

    with open(args.request_file) as f:
        payload = json.load(f)

    # Health check first — friendlier error if the server isn't up
    try:
        with urllib.request.urlopen(f"{args.url}/health", timeout=5) as r:
            health = json.load(r)
        print(f"Connected to model server: {health['model']} (run {health['run_id']})")
    except Exception:
        sys.exit(f"Could not reach {args.url} — is the model server running? See 'Serving a trained model' in SETUP.md")

    req = urllib.request.Request(
        f"{args.url}/predict",
        data=json.dumps(payload).encode(),
        headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        result = json.load(r)

    print()
    for record, pred in zip(payload["records"], result["predictions"]):
        short = ", ".join(f"{k}={v}" for k, v in list(record.items())[:4])
        print(f"  [{short}, ...]  ->  prediction: {pred}")


if __name__ == "__main__":
    main()
