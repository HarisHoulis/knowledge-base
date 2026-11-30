---
domain: python-backend
subdomain: data-visualization
concept: datasette-charts-chart-types
title: datasette-charts 0.5a0 Adds Calendar Heatmaps, Box Plots and Active-Over-Time Charts
sources:
  - title: "datasette-charts 0.5a0"
    url: "https://simonwillison.net/2026/Nov/28/datasette-charts/"
    author: "Simon Willison"
    date: "2026-11-28"
---

# datasette-charts 0.5a0 Adds Calendar Heatmaps, Box Plots and Active-Over-Time Charts

datasette-charts 0.5a0 introduces three new chart types after extensive prototyping: calendar heatmaps, box plots, and an "active over time" chart. Calendar heatmaps represent the density of dates over a year as a heatmap calendar, and the release includes a Datasette Lite demo showing publish dates of releases across the Datasette package ecosystem. Box plots capture the variance of a numeric value by representing quartiles, median, minimum and maximum values. The active-over-time chart detects start/end date pairs and uses them to determine how many records were active during different time periods.

- Three new chart types: calendar heatmap, box plot, and active over time
- Calendar heatmaps visualize date density across a year
- Box plots show quartiles, median, min and max for numeric variance
- Active-over-time charts derive activity counts from start/end date pairs