## 2025-05-14 - Robust Multiselect Pattern in Streamlit
**Learning:** Using `format_func` in `st.multiselect` allows keeping technical keys (like country codes) for stable data processing while showing human-readable labels to users. Combining this with `st.stop()` immediately after the widget for empty selections ensures the application state remains valid and the UI stays clean.
**Action:** Always map technical identifiers to user-friendly names in widgets and use `st.stop()` to handle incomplete user input gracefully.
