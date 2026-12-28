# Second Shift - Case Code-X 2026

Reproducible analysis and local-evidence repository for the **Second Shift** case.

## Contents

- `analysis/common.py`: shared loaders, validation and P&L calculations
- `analysis/step1_pilot_pnl.py`: 12-week pilot P&L
- `analysis/step2_diagnostics.py`: mix, order size, capacity, repeat and waste diagnostics
- `analysis/step3_robustness.py`: event normalisation, leave-one-week-out and concentration tests
- `analysis/step4_launch.py`: dry-season adjustment, partner-versus-own scenarios and switch thresholds
- `analysis/inputs/local_evidence.json`: dated local evidence and source links
- `analysis/outputs/`: generated audit tables
- `analysis/assets/`: source photographs and image credits

The original case inputs under `CODEX2026/` are intentionally excluded from Git.

## Reproduce

```bash
python -m pip install -r requirements.txt
python analysis/step1_pilot_pnl.py
python analysis/step2_diagnostics.py
python analysis/step3_robustness.py
python analysis/step4_launch.py
```

All monetary values are in INR. Generated launch volumes, partner estimates, marketing allocations and replacement assumptions are estimates; consult `analysis/inputs/local_evidence.json` and the CSV outputs for the data lineage.
