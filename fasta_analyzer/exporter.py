from pathlib import Path
import pandas as pd

def export_results(results, output_path):

    output_path = Path(output_path)

    try:
        output_path.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        dataframe = pd.DataFrame(results)

        dataframe.to_csv(
            output_path,
            index=False
        )

    except PermissionError as error:
        raise PermissionError(
            f"Unable to write output file: {output_path}"
        ) from error

    except OSError as error:
        raise OSError(
            f"Error exporting results to {output_path}: {error}"
        ) from error

    if not results:
        raise ValueError("No results to export. The results list is empty.")