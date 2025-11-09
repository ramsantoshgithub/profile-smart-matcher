import pandas as pd
import os

def load_profiles(csv_path=None):
    """Load and return the profiles DataFrame"""
    if csv_path is None:
        # Auto-detect CSV location
        current_dir = os.path.dirname(os.path.abspath(__file__))
        csv_path = os.path.join(current_dir, "csv_ds.csv")
        
        if not os.path.exists(csv_path):
            parent_dir = os.path.dirname(current_dir)
            csv_path = os.path.join(parent_dir, "csv_ds.csv")
    
    try:
        df = pd.read_csv(csv_path)
        print(f"✅ Loaded {len(df)} profiles from: {csv_path}")
        return df
    except Exception as e:
        print(f"❌ Error loading CSV: {e}")
        return None