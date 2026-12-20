"""Create fictional workforce records. No real employees, firms or market benchmarks."""
from pathlib import Path
import numpy as np
import pandas as pd

def generate(n=5000, seed=42):
    r = np.random.default_rng(seed)
    industry = r.choice(['CFD broker','Forex-focused broker','iGaming operator'], n, p=[.33,.32,.35])
    region = r.choice(['Asia Pacific','Europe','Middle East & Africa','Latin America'], n, p=[.46,.26,.12,.16])
    department = r.choice(['Sales & Partnerships','Customer Operations','Technology & Product','Compliance & Risk','Finance','People & Culture','Marketing'], n, p=[.23,.24,.20,.12,.06,.05,.10])
    level = r.choice(['Associate','Specialist','Manager','Director'], n, p=[.37,.37,.20,.06])
    level_i = pd.Series(level).map({'Associate':0,'Specialist':1,'Manager':2,'Director':3}).to_numpy()
    gender = r.choice(['Woman','Man','Nonbinary / self-described','Not disclosed'], n, p=[.47,.46,.035,.035])
    age = r.choice(['18–29','30–39','40–49','50+'], n, p=[.29,.44,.20,.07])
    tenure = np.clip(r.gamma(2.1,1.6,n)+.6*level_i, .1, 15).round(1)
    work = r.choice(['Remote','Hybrid','On-site'], n, p=[.43,.40,.17])
    contract = r.choice(['Permanent','Fixed-term'], n, p=[.86,.14])
    frontline = np.isin(department,['Customer Operations','Sales & Partnerships'])
    shift = np.where(r.random(n)<(.12+.38*frontline+.10*(industry=='iGaming operator')),'Rotating','Standard')
    overtime = np.clip(r.normal(7+5*frontline+5*(shift=='Rotating'),6,n),0,40).round(1)
    salary = np.maximum(9000, np.array([26000,44000,77000,135000])[level_i] * pd.Series(region).map({'Asia Pacific':.85,'Europe':1.35,'Middle East & Africa':1.02,'Latin America':.68}).to_numpy()*np.where(department=='Technology & Product',1.17,1)*r.lognormal(0,.19,n)).round(-2).astype(int)
    engagement = np.clip(r.normal(3.65-.035*overtime+.10*(work=='Hybrid'),.68,n),1,5).round(1)
    manager = np.clip(r.normal(3.75+.28*(engagement-3.5),.64,n),1,5).round(1)
    training = np.clip(r.gamma(3,8,n)+2*level_i,0,100).round(1)
    performance = np.clip(r.normal(3.35+.27*(engagement-3.3),.58,n),1,5).round(1)
    promotion_gap = np.minimum(tenure,np.clip(r.gamma(2,1.2,n),0,8)).round(1)
    # Imperfect associations deliberately built in; protected audit attributes not used.
    # Outcome is sampled, not deterministic; unmeasured factors introduce noise.
    logit = (-1.85 + .095*(overtime-9) - .84*(engagement-3.3) - .45*(manager-3.5)
             -.13*(tenure-3) + .23*(promotion_gap-1.5) + .37*(contract=='Fixed-term')
             + .30*(shift=='Rotating') -.012*(training-24) + .24*(industry=='iGaming operator')
             + .23*(department=='Customer Operations') + r.normal(0,.60,n))
    probability=1/(1+np.exp(-logit))
    left = r.binomial(1,probability)
    engagement[r.random(n)<.07]=np.nan
    manager[r.random(n)<.04]=np.nan
    return pd.DataFrame(dict(employee_id=[f'SYN-{i:05}' for i in range(1,n+1)],
      snapshot_date='2025-12-31',industry=industry,region=region,department=department,job_level=level,
      gender_audit=gender,age_band_audit=age,tenure_years=tenure,work_arrangement=work,
      contract_type=contract,shift_type=shift,monthly_overtime_hours=overtime,
      annual_base_salary_usd=salary,engagement_score=engagement,manager_support_score=manager,
      training_hours_12m=training,performance_score=performance,years_since_promotion_or_hire=promotion_gap,
      voluntary_exit_next_12m=left))

if __name__=='__main__':
    root=Path(__file__).resolve().parents[1]
    df=generate()
    df.to_csv(root/'data'/'synthetic_workforce.csv',index=False)
    print(f'Wrote {len(df):,} records; simulated exit rate={df.voluntary_exit_next_12m.mean():.1%}')
