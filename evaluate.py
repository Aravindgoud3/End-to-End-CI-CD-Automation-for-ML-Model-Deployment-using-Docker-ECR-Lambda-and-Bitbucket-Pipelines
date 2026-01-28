from sklearn.metrics import accuracy_score, classification_report, roc_auc_score

def evaluate(model, X_test, y_test):
    preds = model.predict(X_test)
    probs = model.predict_proba(X_test)[:, 1]

    return {
        "accuracy": accuracy_score(y_test, preds),
        "roc_auc": roc_auc_score(y_test, probs),
        "report": classification_report(y_test, preds)
    }
