# Interactive Sales Data Dashboard

## Overview
This is an interactive dashboard built using **Streamlit**, **Pandas**, **Matplotlib**, and **Seaborn**. The dashboard allows users to explore a mock e-commerce sales dataset. It is built as part of Week 3 of the Data Science & Analytics Internship Track to demonstrate how analysis can be translated into a usable interactive tool.

## What the Dashboard Shows
The dashboard provides a holistic view of sales data through interactive filtering and visualizations:
- **Filtered Raw Data:** A data table dynamically updating to show exact rows matching the selected filters.
- **Quantity by Date:** A bar chart displaying precisely how many items were sold over different dates within the constraints.
- **Rating by Date:** A line chart observing how customer ratings trend over time.
- **Price vs Rating Scatterplot:** A relational view to identify trends between price points and product ratings, segmented by purchase volume.

## Interactive Filters
The left sidebar contains two primary interactive filters to slice the data:
1. **Category Dropdown (`selectbox`):** Allows users to select a single product category (e.g., Electronics, Clothing, Home, Toys). By narrowing down, users can look exclusively at data relevant strictly to that category.
2. **Price Range Slider (`slider`):** Lets users define a minimum and maximum price range. The dataset, charts, and values are automatically updated to reflect elements strictly falling within this financial bracket.

## How to Run it Locally

### Prerequisites
Make sure you have Python installed, then install the required libraries:
```bash
pip install streamlit pandas matplotlib seaborn
```

### Running the Application
From the root of the project directory, run the following command in your terminal:
```bash
streamlit run dashboard.py
```
This will automatically start a local server and open the interactive dashboard in your computer's default web browser.
