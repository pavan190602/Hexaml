# Examples

Everything you need to try HexaML without hunting for your own data.

## `datasets/` — drag these into the dashboard

| File | Predict this column (target) | Type | What it is |
|---|---|---|---|
| `fruit_classification.csv` | `fruit` | classification | Guess the fruit from its weight, size, and color. The easiest one — start here! |
| `student_exams.csv` | `passed_exam` | classification | Will a student pass, based on study hours, sleep, and missed classes? |
| `customer_churn.csv` | `churn` | classification | Will a customer cancel their subscription? Includes messy real-world stuff: missing values, duplicates, an ID column the AI should ignore |
| `house_prices.csv` | `price` | regression | Predict a house's price from its size, age, and neighborhood |

**How to use:** open the dashboard → drag a file onto the upload box → pick the target column from the table above → **Run the pipeline**.

## `predict_requests/` — test a deployed model

After a run completes, HexaML generates a ready-to-run model server in `backend/artifacts/<run_id>/deploy/`. These JSON files are matching example inputs — one per dataset — for asking that model for predictions.

## `client.py` — a tiny test script

Once a model server is running (see "Serving a trained model" in SETUP.md), test it with:

```bash
python examples/client.py examples/predict_requests/house.json
```

It prints each example record and the model's prediction for it. Or use plain curl:

```bash
curl -X POST http://localhost:8080/predict \
  -H "Content-Type: application/json" \
  -d @examples/predict_requests/house.json
```

## Note on these datasets

All four are synthetic (generated with known patterns hidden inside), which makes them perfect for testing — you can check whether the agents actually *find* the patterns. For example, in `student_exams.csv`, studying more and sleeping well genuinely increase the pass rate, and the EDA agent should spot those correlations.
