# subprocess lets Python run other programs, here the notebook runner
import subprocess

# sys gives us the path of the Python inside your .venv, and lets us stop with an error
import sys

# time lets us measure how long each notebook takes
import time

# The notebooks to run, in the order they must run.
# Order matters: 04 creates the clean file that 05 and 06 depend on.
NOTEBOOKS = [
    'notebooks/01_generate_data.ipynb',
    'notebooks/02_profile_data.ipynb',
    'notebooks/03_quality_checks.ipynb',
    'notebooks/04_clean_data.ipynb',
    'notebooks/05_quality_after_cleaning.ipynb',
    'notebooks/06_comparequality.ipynb',
]

for notebook in NOTEBOOKS:
    print('Running', notebook, '...')
    start = time.time()

    # Run the notebook from top to bottom, exactly like pressing Run All.
    # --inplace saves the fresh results back into the same notebook file.
    # The timeout stops a stuck notebook from running forever (600 seconds).
    result = subprocess.run([
        sys.executable, '-m', 'jupyter', 'nbconvert',
        '--to', 'notebook',
        '--execute',
        '--inplace',
        '--ExecutePreprocessor.timeout=600',
        notebook,
    ])

    # A return code of 0 means success; anything else means the notebook failed
    if result.returncode != 0:
        print('FAILED:', notebook)
        print('Stopping, because later notebooks depend on this one.')
        sys.exit(1)

    print('Finished', notebook, 'in', round(time.time() - start), 'seconds')
    print()

print('Pipeline complete')