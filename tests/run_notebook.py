"""Execute notebook code cells in sequence with Python; capture text and PNG outputs.
This is a lightweight smoke test, not a full Jupyter kernel integration test.
Run from any directory: python tests/run_notebook.py
"""
import base64, contextlib, io, json, os, sys
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import IPython.display

ROOT=Path(__file__).resolve().parents[1]
os.chdir(ROOT)
path=ROOT/'notebooks/workforce_intelligence.ipynb'
notebook=json.loads(path.read_text())
scope={'__name__':'__main__'}
def execute():
    count=0
    for i,cell in enumerate(notebook['cells']):
        if cell['cell_type']!='code': continue
        count+=1
        results=[]
        stream=io.StringIO()
        def flush():
            txt=stream.getvalue()
            if txt:
                results.append({'output_type':'stream','name':'stdout','text':txt.splitlines(keepends=True)})
                stream.seek(0);stream.truncate(0)
        def display(*objects, **kwargs):
            flush()
            for obj in objects:
                data={'text/plain':str(obj)}
                if hasattr(obj,'to_html'):
                    data['text/html']=obj.to_html()
                results.append({'output_type':'display_data','data':data,'metadata':{}})
        def show(*args,**kwargs):
            flush()
            for num in plt.get_fignums():
                fig=plt.figure(num)
                buf=io.BytesIO()
                fig.savefig(buf,format='png',dpi=110,bbox_inches='tight')
                results.append({'output_type':'display_data','data':{'image/png':base64.b64encode(buf.getvalue()).decode(),'text/plain':'Matplotlib figure'},'metadata':{}})
        IPython.display.display=display
        plt.show=show
        with contextlib.redirect_stdout(stream):
            exec(compile(''.join(cell['source']),f'notebook_cell_{i+1}','exec'),scope)
        flush()
        cell['execution_count']=count
        cell['outputs']=results
        print(f'PASS: code cell {count}')
    for file in ['cross_validation.csv','holdout_metrics.csv','fairness_audit.csv','holdout_aggregate_scenario.csv',
                 '01_exit_patterns.png','02_workforce_conditions.png','03_model_evaluation.png','05_fairness_screening.png','04_numeric_associations.png','logistic_numeric_associations.csv']:
        assert (ROOT/'outputs'/file).stat().st_size>0,file
    path.write_text(json.dumps(notebook,indent=1),encoding='utf-8')
    print(f'PASS: executed all {count} notebook code cells; verified ten required outputs.')
if __name__=='__main__': execute()
