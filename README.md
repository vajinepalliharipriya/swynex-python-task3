# SWYNEX Task 3 - Expose Reporting API

Python Developer Internship at SWYNEX Technologies.

## Project
A Flask reporting API that exposes invoice summary by customer and returns errors for invalid requests.

## What the API does
- Reads invoice data from practice-data.csv
- Calculates total invoices, total quantity, subtotal, and total amount per customer
- Returns summary in JSON format
- Returns error JSON for missing or invalid customer

## Endpoints
- GET / - API status and endpoint list
- GET /summary - Summary for all 5 customers
- GET /summary/<customer_code> - Summary for one customer
  Example: /summary/Customer Code 1
- GET /customer?customer_code=Customer Code 1 - Summary by query parameter

## Error Handling
- Missing customer_code: 400 error, customer_code is required
- Invalid customer: 404 error, Customer not found
- Invalid endpoint: 404 error, Endpoint not found

## Files
- app.py - Flask API program
- practice-data.csv - Input invoice data
- mock-input.json - Sample input format
- validation-template.csv - 3 validation test cases
- data-dictionary.csv - Column definitions

## How to run
py -m pip install flask
py app.py

Then open http://127.0.0.1:5000/summary

## Validation
T01 Normal case - Pass
T02 Missing or empty input - Pass
T03 Constraint violation - Pass