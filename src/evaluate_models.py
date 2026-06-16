from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score, roc_auc_score

def evaluate_model(model, x_test, y_test):
    pred = model.predict(x_test)

    prob = None
    try:
        prob = model.predict_proba(x_test)[:, 1]
    except:
        pass

    return {
        "accuracy": accuracy_score(y_test, pred),
        "f1": f1_score(y_test, pred),
        "precision": precision_score(y_test, pred),
        "recall": recall_score(y_test, pred),
        "roc_auc": roc_auc_score(y_test, prob) if prob is not None else 0
    }