"""Package-only launcher for existing figure functions; no model evaluation."""
import argparse
import importlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
ROOT = Path(__file__).resolve().parents[1]


def fresh_workspace(output):
    output = output.resolve()
    if output.exists():
        raise FileExistsError('Choose a new output directory: ' + str(output))
    if output == ROOT or ROOT.is_relative_to(output):
        raise ValueError('Output cannot contain the repository')
    if output.is_relative_to(ROOT) and output.relative_to(ROOT).parts[0] != 'runs':
        raise ValueError('Outputs inside the repository must be under runs/')
    output.mkdir(parents=True)
    workspace = output / 'workspace'
    shutil.copytree(ROOT, workspace, ignore=shutil.ignore_patterns('.git', 'runs', '.venv', '__pycache__', '.pytest_cache'))
    return output, workspace


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--figure', required=True, type=int, choices=range(1, 7))
    parser.add_argument('--output', required=True, type=Path)
    args = parser.parse_args()
    output, workspace = fresh_workspace(args.output)
    os.environ['MPLCONFIGDIR'] = str(output / 'matplotlib-cache')
    sys.path.insert(0, str(workspace))
    if args.figure == 1:
        subprocess.run([sys.executable, '-B', str(workspace/'figure1_causal_architecture.py'),
                        '--output', str(output/'Figure_1.svg')], cwd=workspace, check=True)
        subprocess.run([sys.executable, '-B', str(ROOT/'replication/render_original_figures.py'),
                        '--figure', '1', '--workspace', str(workspace), '--output', str(output)],
                       cwd=workspace, check=True)
    elif args.figure == 2:
        subprocess.run([sys.executable, '-B', str(workspace/'figure2_exposure_attenuation.py'),
                        '--input', str(workspace/'manuscript_figure_data/figure2_exposure_race.csv'),
                        '--output', str(output/'Figure_2.svg')], cwd=workspace, check=True)
    elif args.figure == 3:
        subprocess.run([sys.executable, '-B', str(workspace/'manuscript_figure_data/plot_figure3_phase_path_survival_v2.py')], cwd=workspace, check=True)
        for ext in ['svg', 'png']:
            shutil.copyfile(workspace/('manuscript_figure_data/figure3_phase_path_survival_v2.'+ext), output/('Figure_3.'+ext))
    elif args.figure == 4:
        for ext in ['svg', 'png']:
            subprocess.run([sys.executable, '-B', str(workspace/'manuscript_figure_data/plot_figure4_dependence.py'),
                            '--output', str(output/('Figure_4.'+ext))], cwd=workspace, check=True)
    else:
        subprocess.run([sys.executable, '-B', str(ROOT/'replication/render_original_figures.py'),
                        '--figure', str(args.figure), '--workspace', str(workspace),
                        '--output', str(output)], cwd=workspace, check=True)
    (output/'ROUTE.json').write_text(json.dumps(dict(figure=args.figure,
        route='unchanged_figure_functions',
        new_model_trajectories=0, workspace=str(workspace)), indent=2)+'\n')
    print(output)

if __name__ == '__main__':
    main()
