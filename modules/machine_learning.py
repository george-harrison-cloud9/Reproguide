"""
Modul Machine Learning ReproGuide
Mengimplementasikan klasifikasi tingkat pengetahuan (Rendah, Sedang, Tinggi) menggunakan
DecisionTreeClassifier (Algoritma CART / Gini Impurity) dengan atribut campuran:
kategorikal (zona_pengguna, rentang_usia) dan numerik (skor_topik_1..4, skor_rata_rata).
"""

import pandas as pd
from sklearn.tree import DecisionTreeClassifier, export_text
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix,
)
from modules.data_loader import (
    KOLOM_FITUR,
    KOLOM_FITUR_NUMERIK,
    KOLOM_TARGET,
    load_dataset,
)
from modules.profiles import ZONA_LIST, AGE_RANGE_KEYS


class ReproGuideClassifier:
    """
    Kelas pembungkus untuk melatih, mengevaluasi, dan melakukan inferensi
    menggunakan model Decision Tree (Gini Impurity) pada atribut dua zona & 6 rentang usia.
    """

    def __init__(self, criterion="gini", max_depth=4, random_state=42):
        self.criterion = criterion
        self.max_depth = max_depth
        self.random_state = random_state
        self.model = DecisionTreeClassifier(
            criterion=self.criterion,
            max_depth=self.max_depth,
            random_state=self.random_state,
        )
        self.is_trained = False
        self.raw_feature_names = KOLOM_FITUR
        self.encoded_feature_names = (
            [f"zona_{z}" for z in ZONA_LIST]
            + [f"usia_{u}" for u in AGE_RANGE_KEYS]
            + KOLOM_FITUR_NUMERIK
        )
        self.target_name = KOLOM_TARGET
        self.class_names = ["Rendah", "Sedang", "Tinggi"]
        self.metrics = {}
        self.feature_importances_ = None
        self.tree_rules_text = ""

    def _encode_features(self, df_or_row):
        """Mengonversi fitur campuran (kategorikal + numerik) menjadi matriks fitur terenkode."""
        df_in = df_or_row.copy()
        encoded_data = {}
        for z in ZONA_LIST:
            encoded_data[f"zona_{z}"] = (df_in["zona_pengguna"] == z).astype(int)
        for u in AGE_RANGE_KEYS:
            encoded_data[f"usia_{u}"] = (df_in["rentang_usia"] == u).astype(int)
        for col in KOLOM_FITUR_NUMERIK:
            encoded_data[col] = df_in[col].astype(float)
        return pd.DataFrame(encoded_data, columns=self.encoded_feature_names)

    def train(self, df=None, test_size=0.2):
        """Melatih model Decision Tree menggunakan dataset simulasi dua zona & 6 rentang usia."""
        if df is None:
            df = load_dataset()

        X_encoded = self._encode_features(df[self.raw_feature_names])
        y = df[self.target_name]

        X_train, X_test, y_train, y_test = train_test_split(
            X_encoded, y, test_size=test_size, random_state=self.random_state, stratify=y
        )

        self.model.fit(X_train, y_train)
        self.is_trained = True

        y_pred = self.model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        prec_macro = precision_score(y_test, y_pred, average="macro", zero_division=0)
        rec_macro = recall_score(y_test, y_pred, average="macro", zero_division=0)
        f1_macro = f1_score(y_test, y_pred, average="macro", zero_division=0)
        prec_weighted = precision_score(y_test, y_pred, average="weighted", zero_division=0)
        rec_weighted = recall_score(y_test, y_pred, average="weighted", zero_division=0)
        f1_weighted = f1_score(y_test, y_pred, average="weighted", zero_division=0)
        report = classification_report(y_test, y_pred, output_dict=True, zero_division=0)
        cm = confusion_matrix(y_test, y_pred, labels=self.class_names)

        cv_scores = cross_val_score(
            DecisionTreeClassifier(
                criterion=self.criterion,
                max_depth=self.max_depth,
                random_state=self.random_state,
            ),
            X_encoded,
            y,
            cv=5,
        )

        self.feature_importances_ = dict(
            zip(self.encoded_feature_names, self.model.feature_importances_)
        )

        self.tree_rules_text = export_text(
            self.model,
            feature_names=self.encoded_feature_names,
        )

        self.metrics = {
            "accuracy": round(acc * 100, 2),
            "precision_macro": round(prec_macro * 100, 2),
            "recall_macro": round(rec_macro * 100, 2),
            "f1_macro": round(f1_macro * 100, 2),
            "precision_weighted": round(prec_weighted * 100, 2),
            "recall_weighted": round(rec_weighted * 100, 2),
            "f1_weighted": round(f1_weighted * 100, 2),
            "cv_mean": round(cv_scores.mean() * 100, 2),
            "cv_std": round(cv_scores.std() * 100, 2),
            "total_latih": len(X_train),
            "total_uji": len(X_test),
            "confusion_matrix": cm,
            "classification_report": report,
        }

        return self.metrics

    def _extract_decision_path(self, X_encoded):
        """Mengekstrak lintasan aturan IF–THEN yang dilewati untuk satu baris masukan."""
        tree = self.model.tree_
        feature_name = [
            self.encoded_feature_names[i] if i != -2 else "undefined!"
            for i in tree.feature
        ]
        node_indicator = self.model.decision_path(X_encoded)
        leaf_id = self.model.apply(X_encoded)[0]
        node_index = node_indicator.indices[node_indicator.indptr[0]:node_indicator.indptr[1]]

        rules = []
        sample_vals = X_encoded.iloc[0]
        for node_id in node_index:
            if leaf_id == node_id:
                continue
            fname = feature_name[node_id]
            threshold = tree.threshold[node_id]
            val = sample_vals[fname]
            op = "<=" if val <= threshold else ">"
            rules.append(f"{fname} ({val:.1f}) {op} {threshold:.2f}")
        return rules

    def predict(self, user_features):
        """
        Melakukan prediksi tingkat pengetahuan untuk pengguna tunggal.
        user_features: dict berisi zona_pengguna, rentang_usia, skor_topik_1..4, (opsional skor_rata_rata).
        """
        if not self.is_trained:
            self.train()

        if isinstance(user_features, dict):
            s1 = float(user_features.get("skor_topik_1", 0))
            s2 = float(user_features.get("skor_topik_2", 0))
            s3 = float(user_features.get("skor_topik_3", 0))
            s4 = float(user_features.get("skor_topik_4", 0))
            avg = float(user_features.get("skor_rata_rata", round((s1 + s2 + s3 + s4) / 4.0, 1)))
            row_df = pd.DataFrame([{
                "zona_pengguna": user_features.get("zona_pengguna", "Remaja"),
                "rentang_usia": user_features.get("rentang_usia", "Remaja_Awal"),
                "skor_topik_1": s1,
                "skor_topik_2": s2,
                "skor_topik_3": s3,
                "skor_topik_4": s4,
                "skor_rata_rata": avg,
            }])
        else:
            vals = list(user_features)
            avg = round(sum(vals[2:6]) / 4.0, 1) if len(vals) == 6 else vals[6]
            row_df = pd.DataFrame([{
                "zona_pengguna": vals[0],
                "rentang_usia": vals[1],
                "skor_topik_1": vals[2],
                "skor_topik_2": vals[3],
                "skor_topik_3": vals[4],
                "skor_topik_4": vals[5],
                "skor_rata_rata": avg,
            }])

        X_input = self._encode_features(row_df)
        prediction = self.model.predict(X_input)[0]

        probabilities = {}
        if hasattr(self.model, "predict_proba"):
            probs = self.model.predict_proba(X_input)[0]
            for cls, prob in zip(self.model.classes_, probs):
                probabilities[cls] = round(prob * 100, 1)

        decision_path = self._extract_decision_path(X_input)

        return {
            "kategori_prediksi": prediction,
            "probabilitas": probabilities,
            "decision_path": decision_path,
            "input_digunakan": row_df.iloc[0].to_dict(),
        }

    def get_model_info(self):
        """Mengembalikan informasi ringkas mengenai konfigurasi dan performa model."""
        return {
            "algoritma": "DecisionTreeClassifier (CART)",
            "kriteria_pemisahan": "Gini Impurity",
            "kedalaman_maksimal": self.max_depth,
            "random_state": self.random_state,
            "status_pelatihan": "Sudah Dilatih" if self.is_trained else "Belum Dilatih",
            "metrik": self.metrics,
            "fitur_penting": self.feature_importances_,
            "aturan_pohon": self.tree_rules_text,
        }
