"""Лабораторная №20: построение сводных графиков."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

def make_plots(df,out_dir="results"):
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True)
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    counts=df["passed"].value_counts().sort_index()
    axes[0].bar(["не сдал","сдал"],[counts.get(0,0),counts.get(1,0)])
    axes[0].set_title("Распределение целевой переменной")
    corr=df.corr(numeric_only=True)["passed"].drop("passed").sort_values()
    axes[1].barh(corr.index,corr.values); axes[1].set_title("Корреляция с результатом")
    fig.tight_layout(); path=out/"pipeline_charts.png"
    fig.savefig(path,dpi=150,bbox_inches="tight"); plt.close(fig)
    return path
