## 2024-05-20 - Graceful Handling of Empty States

**Learning:** When a user's filtering action results in an empty data set, the application should not proceed to render downstream components that will inevitably fail or display nonsensical information. Displaying partial or broken UI elements can confuse and frustrate users, making the application feel brittle.

**Action:** For data-driven components, always check if the dataset is empty after filtering. If it is, halt further rendering and display a clear, helpful message that guides the user on how to proceed. In this case, using `st.info()` to prompt the user to select a country and `st.stop()` to prevent the chart and metrics from rendering provides a much cleaner and more professional user experience.
