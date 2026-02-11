from core.data_extractor import extract_accounting_data
from core.feature_engineering import create_features

def build_training_dataset():

    raw_df = extract_accounting_data()

    feature_df = create_features(raw_df)

    return feature_df
