import os


def enabled_features():
    features = ["profile"]
    if os.getenv("ENABLE_BETA") == "1":
        features.append("beta-label")
    return features
