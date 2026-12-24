"""Лабораторная №20: генерация и очистка данных."""
import numpy as np
import pandas as pd

def generate_data(n=200,seed=42):
    rng=np.random.default_rng(seed)
    ages=rng.integers(17,40,n); attendance=np.round(rng.uniform(30,100,n),1); homework=np.round(rng.uniform(0,100,n),1)
    logit=-6+.09*attendance+.03*homework-.02*ages
    passed=(rng.uniform(0,1,n)<1/(1+np.exp(-logit))).astype(int)
    df=pd.DataFrame({"age":ages,"attendance":attendance,"homework":homework,"passed":passed})
    df=pd.concat([df,df.sample(6,random_state=seed+1)],ignore_index=True)
    for col in ["age","attendance","homework"]:
        df.loc[rng.choice(len(df),4,replace=False),col]=np.nan
    return df

def clean_data(df):
    result=df.drop_duplicates().copy()
    for col in ["age","attendance","homework"]:
        result[col]=result[col].fillna(result[col].median())
    return result
