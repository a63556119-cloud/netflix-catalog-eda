"""Run this project's notebook in order using in-process IPython."""
import os
from pathlib import Path

import nbformat
from IPython.core.interactiveshell import InteractiveShell
from IPython.utils.capture import capture_output

def main():
    os.chdir(Path(__file__).resolve().parent)
    os.environ["MPLBACKEND"] = "Agg"
    path = Path("netflix_eda.ipynb")
    notebook = nbformat.read(path, as_version=4)
    shell = InteractiveShell.instance()
    sequence = 0
    for cell in notebook.cells:
        if cell.cell_type != "code":
            continue
        sequence += 1
        with capture_output() as result:
            run = shell.run_cell(cell.source)
        run.raise_error()
        cell.execution_count = sequence
        cell.outputs = []
        for stream in ("stdout", "stderr"):
            value = getattr(result, stream)
            if value:
                cell.outputs.append(nbformat.v4.new_output("stream", name=stream, text=value))
        for item in result.outputs:
            cell.outputs.append(nbformat.v4.new_output(
                "display_data", data=item.data, metadata=item.metadata))
    nbformat.validate(notebook)
    nbformat.write(notebook, path)
    print(f"All {sequence} code cells passed. Updated the notebook, figures and tables.")

if __name__ == "__main__":
    main()
