## 2026-02-04 - [Display Names vs. Technical Keys]
**Learning:** In Streamlit, `st.multiselect` can use `format_func` to display human-readable names while keeping technical keys (like country codes) for logic. This prevents breaking data filtering while significantly improving usability. Sorting these labels alphabetically is crucial for discoverability in long lists.
**Action:** Always check if widgets are displaying raw database keys and replace them with formatted names using `format_func` or similar mapping techniques.

## 2026-02-04 - [Streamlit Visual Verification]
**Learning:** When visually verifying Streamlit apps with Playwright, `full_page=True` screenshots may not capture the entire dynamic layout. Targeting specific components (e.g., `.stVegaLiteChart`, `.stMetric`) and using `scroll_into_view_if_needed()` is more reliable.
**Action:** Use targeted element screenshots for complex Streamlit layouts during verification.
