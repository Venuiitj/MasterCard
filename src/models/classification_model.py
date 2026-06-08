"""
models/classification_model.py

Train basic classification models for merchant adoption prediction.
"""
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score

def prepare_features(merchant_features: pd.DataFrame, labels: pd.Series):
    df = merchant_features.set_index('merchant_id').join(labels).fillna(0).reset_index()
    X = df.drop(['merchant_id','label'], axis=1, errors='ignore')
    y = df['label'] if 'label' in df.columns else pd.Series([0]*len(df))
    return X, y

def train_logistic(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    clf = LogisticRegression(max_iter=500)
    clf.fit(X_train, y_train)
    probs = clf.predict_proba(X_test)[:,1]
    auc = roc_auc_score(y_test, probs)
    return {'model': clf, 'auc': auc, 'X_test': X_test, 'y_test': y_test, 'probs': probs}
