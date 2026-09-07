from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.ensemble import RandomForestClassifier
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split, cross_val_score, StratifiedKFold
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, classification_report, confusion_matrix
from collections import defaultdict
import numpy as np
from data_loader import load_industrial_dataset

# Class merging map: combine similar categories for better generalization
CLASS_MAP = {
    "Slip/Fall": "Fall/Slip",
    "Fall": "Fall/Slip",
    "Chemical Spill": "Chemical/Gas Release",
    "Chemical": "Chemical/Gas Release",
    "Explosion": "Chemical/Gas Release",
    "Fire": "Chemical/Gas Release",
    "Burn": "Thermal/Burn",
    "Cut": "Cut/Abrasion",
    "Electrical Shock": "Electrical",
    "Electrical": "Electrical",
    "Crush": "Mechanical/Crush",
    "Manual Tools": "Manual/Mechanical",
}

# Threshold below which we flag as "Novel/Unknown" hazard
UNKNOWN_THRESHOLD = 0.35

class ClassificationEngine:
    def __init__(self):
        self.model = make_pipeline(
            TfidfVectorizer(
                max_features=3000,
                ngram_range=(1, 3),
                min_df=1,
                max_df=0.9,
                sublinear_tf=True
            ),
            RandomForestClassifier(
                n_estimators=300,
                max_depth=None,
                min_samples_split=2,
                min_samples_leaf=1,
                class_weight="balanced",
                random_state=42,
                n_jobs=-1
            )
        )

        # Train on expanded dataset with class merging
        dataset = load_industrial_dataset()
        X_all = [record["Description"] for record in dataset]
        y_raw = [record["Critical Risk"] for record in dataset]

        # Merge similar classes for better generalization
        y_all = [CLASS_MAP.get(label, label) for label in y_raw]

        # 80/20 train/test split — kept for quick sanity check only
        X_train, X_test, y_train, y_test = train_test_split(
            X_all, y_all, test_size=0.2, random_state=42, stratify=y_all
        )
        self.model.fit(X_train, y_train)
        y_pred_test = self.model.predict(X_test)
        self.test_accuracy = accuracy_score(y_test, y_pred_test)

        # ─── Proper 5-Fold Stratified CV for honest per-class metrics ───
        self.labels = sorted(set(y_all))
        skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

        # Aggregate predictions across all folds → single honest report
        y_true_all, y_pred_all = [], []
        for train_idx, val_idx in skf.split(X_all, y_all):
            X_tr = [X_all[i] for i in train_idx]
            y_tr = [y_all[i] for i in train_idx]
            X_val = [X_all[i] for i in val_idx]
            y_val = [y_all[i] for i in val_idx]
            fold_model = make_pipeline(
                TfidfVectorizer(max_features=3000, ngram_range=(1, 3), min_df=1, max_df=0.9, sublinear_tf=True),
                RandomForestClassifier(n_estimators=300, class_weight="balanced", random_state=42, n_jobs=-1)
            )
            fold_model.fit(X_tr, y_tr)
            y_true_all.extend(y_val)
            y_pred_all.extend(fold_model.predict(X_val))

        # CV-based classification report — realistic unseen-data metrics
        self.cv_accuracy = accuracy_score(y_true_all, y_pred_all)
        cv_report = classification_report(y_true_all, y_pred_all, target_names=self.labels, output_dict=True, zero_division=0)
        self.classification_report_dict = {}
        for label in self.labels:
            self.classification_report_dict[label] = {
                'precision': round(cv_report[label]['precision'], 3),
                'recall': round(cv_report[label]['recall'], 3),
                'f1-score': round(cv_report[label]['f1-score'], 3),
                'support': int(cv_report[label]['support']),
            }
        self.classification_report_dict['accuracy'] = round(cv_report['accuracy'], 3)
        self.classification_report_dict['macro avg'] = {
            'precision': round(cv_report['macro avg']['precision'], 3),
            'recall': round(cv_report['macro avg']['recall'], 3),
            'f1-score': round(cv_report['macro avg']['f1-score'], 3),
        }

        # Confusion matrix from CV aggregated predictions
        self.confusion_matrix = confusion_matrix(y_true_all, y_pred_all, labels=self.labels)

        # Macro averages from CV
        p, r, f1, _ = precision_recall_fscore_support(y_true_all, y_pred_all, average='macro', zero_division=0)
        self.precision_macro = p
        self.recall_macro = r
        self.f1_macro = f1

        # Cross-validation scores
        self.cv_scores = cross_val_score(self.model, X_all, y_all, cv=min(5, len(set(y_all))), scoring='f1_macro')
        self.train_size = len(X_train)
        self.test_size = len(X_test)

        print(f"[classifier] Trained on {len(X_train)} reports, test accuracy: {self.test_accuracy*100:.1f}%")
        print(f"[classifier] Precision: {self.precision_macro*100:.1f}%, Recall: {self.recall_macro*100:.1f}%, F1: {self.f1_macro*100:.1f}%")
        print(f"[classifier] Classes: {sorted(set(y_all))}")

        # Re-train on full data for deployment
        self.model.fit(X_all, y_all)

    def classify(self, text: str) -> str:
        """Simple classification — returns class label."""
        return self.classify_with_confidence(text)["class"]

    def classify_with_confidence(self, text: str) -> dict:
        """Classification with confidence score, per-class probabilities, and novelty detection."""
        probabilities = self.model.predict_proba([text])[0]
        classes = self.model.classes_
        max_idx = np.argmax(probabilities)
        confidence = probabilities[max_idx]
        predicted_class = classes[max_idx]

        # Build per-class breakdown
        per_class = {}
        for cls, prob in zip(classes, probabilities):
            per_class[cls] = round(float(prob) * 100, 1)

        # Sort by probability descending
        per_class_sorted = dict(sorted(per_class.items(), key=lambda x: x[1], reverse=True))

        # Novelty detection: if top prediction confidence is low, flag as novel
        is_novel = bool(confidence < UNKNOWN_THRESHOLD)
        final_class = "Novel Hazard (Low Confidence)" if is_novel else predicted_class

        return {
            "class": final_class,
            "confidence": round(float(confidence) * 100, 1),
            "per_class": per_class_sorted,
            "is_novel": bool(is_novel),
            "second_choice": classes[np.argsort(probabilities)[-2]] if len(classes) > 1 else None,
            "second_choice_confidence": round(float(np.sort(probabilities)[-2]) * 100, 1) if len(classes) > 1 else 0,
        }

    def get_metrics(self) -> dict:
        """Return full ML evaluation metrics for benchmark display."""
        return {
            "test_accuracy": round(self.test_accuracy * 100, 1),
            "cv_accuracy": round(self.cv_accuracy * 100, 1),
            "num_classes": len(set(CLASS_MAP.values())),
            "class_mapping": CLASS_MAP,
            "labels": self.labels,
            "classification_report": self.classification_report_dict,
            "confusion_matrix": self.confusion_matrix.tolist(),
            "precision_macro": round(self.precision_macro * 100, 1),
            "recall_macro": round(self.recall_macro * 100, 1),
            "f1_macro": round(self.f1_macro * 100, 1),
            "train_size": self.train_size,
            "test_size": self.test_size,
            "cv_scores": [round(s * 100, 1) for s in self.cv_scores],
            "cv_mean": round(float(np.mean(self.cv_scores)) * 100, 1),
            "cv_std": round(float(np.std(self.cv_scores)) * 100, 1),
        }


classifier = None
def get_classification_engine():
    global classifier
    if classifier is None:
        classifier = ClassificationEngine()
    return classifier
