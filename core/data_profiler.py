import pandas as pd

class DataProfiler:
    def __init__(self, df: pd.DataFrame):
        self.df = df

    def profile(self):
        profile = {}

        for col in self.df.columns:
            profile[col] = {
                "dtype": str(self.df[col].dtype),
                "missing_values": int(self.df[col].isnull().sum()),
                "unique_values": int(self.df[col].nunique()),
                "sample_values": ", ".join(
                    map(str, self.df[col].dropna().unique()[:3])
                )
            }

        return profile
