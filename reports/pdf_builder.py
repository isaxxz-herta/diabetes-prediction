from reportlab.platypus import SimpleDocTemplate, Paragraph, Table, Spacer
from reportlab.lib.styles import getSampleStyleSheet

def create_pdf(path, results, best_model):
    doc = SimpleDocTemplate(path)
    styles = getSampleStyleSheet()
    content = []

    content.append(Paragraph("Diabetes Prediction Report", styles["Title"]))
    content.append(Spacer(1, 12))

    table_data = [["Model", "Accuracy", "F1", "Precision", "Recall", "ROC-AUC"]]

    for model, metrics in results.items():
        table_data.append([
            model,
            round(metrics["accuracy"], 4),
            round(metrics["f1"], 4),
            round(metrics["precision"], 4),
            round(metrics["recall"], 4),
            round(metrics["roc_auc"], 4)
        ])

    content.append(Table(table_data))
    content.append(Spacer(1, 12))

    content.append(Paragraph(f"Best Model: {best_model}", styles["Heading2"]))

    doc.build(content)