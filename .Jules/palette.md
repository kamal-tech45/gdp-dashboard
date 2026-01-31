## 2026-01-31 - Improving Country Selection Discoverability
**Learning:** Using ISO codes (DEU, FRA) in multi-select widgets creates high cognitive load for users who must translate these to names. Providing full names while sorting them alphabetically by the display name significantly improves discoverability.
**Action:** Always use `format_func` in Streamlit's `st.multiselect` to show human-readable labels and ensure the underlying options are sorted based on these labels.

## 2026-01-31 - Handling Empty Selection States in Streamlit
**Learning:** Streamlit apps can look broken or show errors when dataframes become empty due to user selection. A clear warning message followed by `st.stop()` provides a much cleaner UX by hiding potentially broken UI components.
**Action:** Implement `st.stop()` early in the execution flow if mandatory inputs are missing, coupled with a helpful `st.warning`.
