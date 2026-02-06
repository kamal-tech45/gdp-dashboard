## 2025-05-15 - Improving Discoverability in Multi-Select Widgets
**Learning:** In Streamlit apps with long lists of options (like countries), using ISO codes is confusing for users. Using `st.multiselect` with `format_func` allows displaying human-readable names while maintaining stable internal keys (codes). Combined with alphabetical sorting by the display name, it significantly improves discoverability.
**Action:** Always use `format_func` to map technical IDs to human-friendly labels in selection widgets, and ensure options are sorted by the display label.

## 2025-05-15 - Robust Empty State Handling in Streamlit
**Learning:** Streamlit apps often fail cryptically when no items are selected in a multiselect. A pattern of `if not selected_items: st.warning(...); st.stop()` provides immediate, actionable feedback and prevents downstream runtime errors.
**Action:** Implement explicit empty-state checks with `st.stop()` immediately following critical user input widgets.
