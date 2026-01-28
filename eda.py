def eda_summary(df):
    return {
        "shape": df.shape,
        "columns": df.columns.tolist(),
        "nulls": df.isnull().sum().to_dict(),
        "duplicates": df.duplicated().sum(),
        "target_classes": df["Placement_Status"].unique().tolist()
    }
