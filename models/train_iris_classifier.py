"""Train a simple Iris classifier and export the fitted model."""

from pathlib import Path

from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, classification_report
from sklearn.model_selection import train_test_split
import joblib


def main() -> None:
    X, y = load_iris(return_X_y=True)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42, stratify=y
    )

    model = LogisticRegression(max_iter=500, solver="lbfgs", multi_class="auto")
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Validation accuracy: {accuracy:.3f}")
    print("Classification report:\n" + classification_report(y_test, y_pred))

    artifacts_dir = Path("artifacts")
    artifacts_dir.mkdir(exist_ok=True)
    model_path = artifacts_dir / "iris_logreg.joblib"
    joblib.dump(model, model_path)
    print(f"Saved trained model to {model_path.resolve()}")


if __name__ == "__main__":
    main()
