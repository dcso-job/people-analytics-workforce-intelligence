"""Check deterministic source data, labels, dictionary and missingness."""
from pathlib import Path
import sys
import pandas as pd
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from src.generate_data import generate
df=pd.read_csv(ROOT/'data'/'synthetic_workforce.csv')
pd.testing.assert_frame_equal(df,generate(),check_dtype=False)
dictionary=pd.read_csv(ROOT/'data'/'data_dictionary.csv')
assert list(dictionary.column)==list(df.columns)
assert df.shape==(5000,20)
assert df.employee_id.is_unique
assert df.voluntary_exit_next_12m.isin([0,1]).all()
assert df.voluntary_exit_next_12m.sum()==1212
assert df.isna().sum().drop(['manager_support_score','engagement_score']).sum()==0
print('PASS: deterministic data, 5,000 unique IDs, 20 documented columns, target validity and intended missingness.')
