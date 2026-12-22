# Design
Each CSV row represents an aggregated log window. Required numeric fields: failed_logins, requests, bytes_out, unique_destinations. Optional sample labels are never features.
Isolation Forest fits only on normal baseline windows. Higher scores indicate greater isolation. The cutoff is a quantile of baseline risk, not a guarantee that monitoring alerts will match the requested fraction.
The deviation indicator selects the feature with greatest absolute baseline z-score; it is independent of the model and not a causal attribution.
Use a real clean baseline and analyst feedback before deployment.
