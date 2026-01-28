from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
from config import NUMERIC_COLS, CATEGORICAL_COLS

def build_pipelines():
    preprocessor = ColumnTransformer(
        transformers=[
            ("num", StandardScaler(), NUMERIC_COLS),
            ("cat", OneHotEncoder(handle_unknown="ignore"), CATEGORICAL_COLS)
        ]
    )

    pipelines = {
        "knn": Pipeline([
            ("preprocessing", preprocessor),
            ("model", KNeighborsClassifier())
        ]),
        "decision_tree": Pipeline([
            ("preprocessing", preprocessor),
            ("model", DecisionTreeClassifier(random_state=42))
        ]),
        "random_forest": Pipeline([
            ("preprocessing", preprocessor),
            ("model", RandomForestClassifier(n_estimators=100, random_state=42))
        ]),
        "xgboost": Pipeline([
            ("preprocessing", preprocessor),
            ("model", xgb.XGBClassifier(
                eval_metric="logloss",
                random_state=42
            ))
        ])
    }

    return pipelines
