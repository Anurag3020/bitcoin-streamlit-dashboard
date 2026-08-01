import joblib

models = [
    "btc_rf_model.pkl",
    "btc_lr_model.pkl",
    "btc_gb_model.pkl",
    "btc_scaler.pkl",
    "btc_feature_cols.pkl"
]

for m in models:
    print("="*60)
    print(m)

    try:
        obj = joblib.load("models/" + m)
        print("SUCCESS")
        print(type(obj))
    except Exception as e:
        print("FAILED")
        print(e)