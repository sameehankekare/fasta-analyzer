from pathlib import Path
import pandas as pd

def export_results(results, output_path): 
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    df = pd.DataFrame(results)
    df.to_csv(output_path, index=False)
