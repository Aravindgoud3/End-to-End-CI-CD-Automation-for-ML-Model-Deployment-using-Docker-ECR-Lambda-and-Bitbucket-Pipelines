from config import DATA_PATH, TARGET_COL, MODEL_DIR
from data_loader import load_data
from eda import eda_summary
from eda_plots import run_eda_plots
from preprocessing import split_data, encode_target
from pipelines import build_pipelines
from train import train_models
from evaluate import evaluate
from model_io import save_model

def main():
    df = load_data(DATA_PATH)
    print("EDA:", eda_summary(df))
    run_eda_plots(df)

    X = df.drop(TARGET_COL, axis=1)
    y = df[TARGET_COL]

    X_train, X_test, y_train, y_test = split_data(X, y)
    y_train, y_test, _ = encode_target(y_train, y_test)

    pipelines = build_pipelines()
    trained_models = train_models(pipelines, X_train, y_train)

    best_auc = 0
    best_model = None

    for name, model in trained_models.items():
        results = evaluate(model, X_test, y_test)
        print(f"\n{name}")
        print("Accuracy:", results["accuracy"])
        print("ROC-AUC:", results["roc_auc"])
        print(results["report"])

        if results["roc_auc"] > best_auc:
            best_auc = results["roc_auc"]
            best_model = model

    save_model(best_model, f"{MODEL_DIR}/best_model.pkl")

if __name__ == "__main__":
    main()
