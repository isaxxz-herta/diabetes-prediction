import config
from src.data_loader import load_data
from src.train_models import get_models
from src.evaluate_models import evaluate_model
from src.select_model import select_best_model
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from joblib import dump

from src.preprocess import build_preprocessor
from reports.pdf_builder import create_pdf

x, y = load_data()

categorical_features = ["smoking_history"]
numeric_features = [col for col in x.columns if col not in categorical_features]

preprocessor = build_preprocessor(numeric_features, categorical_features)

x_train, x_test, y_train, y_test = train_test_split(
    x, y,
    test_size=config.test_size,
    random_state=config.random_state
)

models = get_models()

results = {}
trained_models = {}

for name, model in models.items():
    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", model)
    ])

    pipeline.fit(x_train, y_train)
    metrics = evaluate_model(pipeline, x_test, y_test)

    results[name] = metrics
    trained_models[name] = pipeline

best_model_name = select_best_model(results)
best_model = trained_models[best_model_name]

dump(best_model, "models/champion_model.pkl")

create_pdf("reports/report.pdf", results, best_model_name)

print(results)
print("Best Model:", best_model_name)