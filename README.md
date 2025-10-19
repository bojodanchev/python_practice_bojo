# Python Practice Pack

Four short, hands-on Python drills plus a tiny end-to-end machine learning demo you can run locally.

## Project layout
- `practices/` – starter scripts for the core Python exercises.
- `solutions/` – reference implementations for each exercise.
- `models/train_iris_classifier.py` – trains and exports a logistic-regression model on the Iris dataset.
- `data/` – small CSV/JSON files used by the drills.
- `artifacts/` – created automatically; stores trained model assets.

## Setup
1. Install Python 3.10 or newer.
2. (Recommended) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   source .venv/bin/activate            # Windows: .venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

## Running the drills
Execute any practice script from the project root:
```bash
python practices/01_lists_dicts_loops.py
python practices/02_strings.py
python practices/03_io_json_csv.py
python practices/04_api_parse_compute.py
```
Each script prints its results to the console; the matching solution is in `solutions/`.

## Training the sample ML model
The `models/train_iris_classifier.py` script trains a logistic-regression classifier using scikit-learn's Iris dataset, prints key metrics, and writes the fitted model to `artifacts/iris_logreg.joblib`.

```bash
python models/train_iris_classifier.py
```

After running, you should see validation accuracy and a classification report. The serialized model can be loaded later with `joblib.load("artifacts/iris_logreg.joblib")` for inference or further evaluation.

## Next steps
- Swap in your own dataset by editing `train_iris_classifier.py`.
- Extend the pipeline with feature engineering, cross-validation, or experiment tracking tools as needed.
