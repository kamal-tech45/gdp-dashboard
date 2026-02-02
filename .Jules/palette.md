## 2025-05-22 - Human-Readable IDs in Streamlit
**Learning:** In Streamlit, when using widgets like `st.multiselect` with technical IDs (like ISO country codes), it's highly beneficial for UX to use `format_func` to display human-readable names. Additionally, options should be sorted by the display name, not the ID, to match user expectations.
**Action:** Always pre-calculate a lookup dictionary for `format_func` and sort the underlying option list by the intended display names.

## 2025-05-22 - Graceful Data Failures in Metrics
**Learning:** Metric components (like `st.metric`) often fail or look unpolished when data is missing (NaN) or zero (causing division errors). Users prefer 'n/a' or a clear indicator over 'nan' or error messages.
**Action:** Implement explicit checks for `math.isnan()` and zero divisors before rendering metric values and deltas.
