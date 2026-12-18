# Cloud Cost Calculator

## Overview

A Python-based application designed to estimate cloud
infrastructure costs based on compute usage, storage
consumption, and data transfer.

The application helps users understand cloud pricing,
monitor estimated expenses, and evaluate monthly budgets.

## Features

- Compute cost calculation
- Storage cost estimation
- Data transfer cost calculation
- Monthly and annual cost estimation
- Budget monitoring and alerts
- Service-wise cost distribution
- Highest cost service identification
- Input validation
- Multiple cost calculations

## Technologies Used

- Python 3.6+
- Decimal Module
- Python Standard Library

## Pricing Model

The application uses the following sample pricing rates.

| Service | Pricing |
|---------|---------|
| Compute | $0.05 per server hour |
| Storage | $0.023 per GB/month |
| Data Transfer | $0.09 per GB |

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/siddardhak69/cloud-cost-calculator.git
```

Navigate to the project directory:

```bash
cd cloud-cost-calculator
```

Run the application:

```bash
python3 cloud_cost_calculator.py
```

## Sample Input

| Parameter | Value |
|-----------|-------|
| Number of Servers | 2 |
| Monthly Hours per Server | 720 |
| Storage | 100 GB |
| Data Transfer | 50 GB |
| Monthly Budget | $100 |

## Sample Output

```text
=============================================
          CLOUD COST REPORT
=============================================
Compute                   $72.00
Storage                   $2.30
Data Transfer             $4.50
---------------------------------------------
Monthly Cost:            $78.80
Annual Cost:             $945.60
Monthly Budget:          $100.00
---------------------------------------------
Status: Within Budget
Remaining Budget: $21.20

Highest Cost Service: Compute

Cost Distribution
Compute: 91.37%
Storage: 2.92%
Data Transfer: 5.71%
=============================================
```

## Cost Calculation

- Compute Cost = Servers × Monthly Hours × Hourly Rate
- Storage Cost = Storage Usage × Storage Rate
- Transfer Cost = Data Transfer × Transfer Rate
- Monthly Cost = Compute + Storage + Transfer
- Annual Cost = Monthly Cost × 12

## Future Enhancements

- AWS, Azure and Google Cloud pricing integration
- Real-time pricing API integration
- Interactive cost visualization dashboard
- CSV and PDF report generation
- Cloud cost optimization recommendations
- Historical cost tracking

## Disclaimer

This project uses sample pricing rates for educational
purposes. Actual cloud service costs may vary depending
on the provider, region, usage, and pricing model.

## Author

Siddardha Kattepogu

GitHub: https://github.com/siddardhak69
