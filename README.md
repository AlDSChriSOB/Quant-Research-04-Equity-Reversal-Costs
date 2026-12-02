# Equity reversal: friction sensitivity

Published US cross-sectional daily short-term reversal factor, calendar 2010–2025. The deduction is a hypothetical daily drag in basis points; realised turnover, financing, borrow, and impact are unavailable. No current-constituent universe was built: survivorship and point-in-time inputs follow provider construction and were not independently audited. Subperiods are descriptive and not held-out strategy selection. No investment recommendation.

Run `python refresh.py` from this folder (Python standard library; provider access required) or pass `--archive path/to/official.zip`. Open `index.html`; `results.json` is machine-readable and pins the input hash. Only derived results are included, not the market-data ZIP. Check provider licence before reusing or redistributing the underlying rows.

[Provider documentation](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/data_library/det_st_rev_factor_daily.html) · [Download source](https://mba.tuck.dartmouth.edu/pages/faculty/ken.french/ftp/F-F_ST_Reversal_Factor_daily_CSV.zip)

Run `python run.py --test` for the mathematical checks. For R04, this also tests the auxiliary FRED-index directional cash-P&L example if running its test; the reported result is the French factor analysis instead.

