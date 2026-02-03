# Palette's Journal - GDP Dashboard

## 2025-05-22 - Human-readable labels in Streamlit
**Learning:** Using technical codes (like ISO country codes) in UI widgets is a barrier to entry. Streamlit's `st.multiselect` with `format_func` allows a clean separation between logical identifiers and human-readable labels, significantly improving accessibility and discoverability.
**Action:** Always provide a `format_func` for widgets that use technical identifiers, and sort options by their display names rather than their identifiers.
