
# AI-Powered Customer Support Ticket Triage System

## Project Overview

The AI-Powered Customer Support Ticket Triage System automates the analysis, classification, prioritization and routing of customer support tickets using Google Gemini AI.

The system reduces manual ticket handling by identifying the complaint category, urgency, customer sentiment and appropriate support team. It also generates a professional draft response for each customer complaint.

An interactive dashboard allows users to analyze individual tickets, upload multiple tickets through CSV files, monitor ticket statistics and review historical records.

## Features

- AI-powered ticket classification
- Priority classification from P1 to P4
- Customer sentiment analysis
- Automatic support team assignment
- AI-generated draft replies
- Structured JSON output
- Pydantic schema validation
- Automatic retry mechanism for temporary API failures
- Single ticket analysis
- Bulk CSV ticket classification
- SQLite database storage
- Interactive analytics dashboard
- Ticket search and filtering
- Model accuracy evaluation
- Confusion matrix visualization

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Google Gemini AI | Ticket classification |
| FastAPI | REST API development |
| Pydantic | Structured output validation |
| SQLite | Database management |
| HTML | Website structure |
| CSS | Website styling |
| JavaScript | Frontend functionality |
| Chart.js | Interactive dashboard charts |
| Pandas | Dataset processing |
| Matplotlib | Evaluation graphs |
| Seaborn | Confusion matrix visualization |
| Scikit-learn | Model evaluation |
| Google Colab | Development environment |
| GitHub | Version control |

## System Architecture

Customer Ticket Input
        |
        v
FastAPI Backend
        |
        v
Gemini AI Classification
        |
        v
Pydantic JSON Validation
        |
        v
SQLite Database
        |
        v
Interactive Dashboard

## Ticket Categories

- Billing
- Technical
- Account
- Delivery
- Order
- Security
- General
- Other

## Priority Levels

| Priority | Description |
|---|---|
| P1 | Critical issues, security threats and fraud |
| P2 | High-priority payment or urgent service issues |
| P3 | Medium-priority order and delivery issues |
| P4 | Low-priority enquiries and feedback |

## Sentiment Classification

- Angry
- Frustrated
- Neutral
- Positive

## Dataset

The project uses 40 synthetic customer support tickets covering e-commerce, food delivery and financial services.

A separate evaluation dataset containing 20 fictional tickets with predefined reference labels was used to evaluate classification performance.

## Model Evaluation

| Metric | Accuracy |
|---|---:|
| Category Accuracy | 95% |
| Priority Accuracy | 95% |
| Sentiment Accuracy | 95% |
| Team Accuracy | 95% |
| Overall Accuracy | 95% |
| Exact Match Accuracy | 90% |
| Execution Success Rate | 100% |

The system correctly predicted 76 out of 80 individual classification attributes.

18 out of 20 tickets were correctly classified across all four attributes.

Two temporary API failures were successfully recovered using the automatic retry mechanism.

These results are based on a small synthetic evaluation dataset and do not guarantee equivalent performance on real-world customer data.

## Evaluation Graphs

### Accuracy Comparison

![Accuracy Comparison](evaluation/accuracy_comparison.png)

### Category Confusion Matrix

![Category Confusion Matrix](evaluation/category_confusion_matrix.png)

### Priority Confusion Matrix

![Priority Confusion Matrix](evaluation/priority_confusion_matrix.png)

### Sentiment Confusion Matrix

![Sentiment Confusion Matrix](evaluation/sentiment_confusion_matrix.png)

### Team Confusion Matrix

![Team Confusion Matrix](evaluation/team_confusion_matrix.png)

### Exact Match Performance

![Exact Match Performance](evaluation/exact_match_performance.png)

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | / | API health check |
| GET | /dashboard | Website dashboard |
| POST | /classify | Classify a single ticket |
| POST | /upload | Classify tickets from CSV |
| GET | /tickets | Retrieve classified tickets |
| GET | /statistics | Retrieve dashboard analytics |
| GET | /docs | Interactive API documentation |

## Installation and Execution

1. Clone or download the GitHub repository.

2. Open a terminal inside the project folder.

3. Install the required dependencies:

   pip install -r requirements.txt

4. Set the GOOGLE_API_KEY environment variable using your own Gemini API key.

5. Start the FastAPI server:

   uvicorn main:app --host 0.0.0.0 --port 8000

6. Open the following URL in your browser:

   http://localhost:8000/dashboard

## CSV Upload Format

The CSV file must contain the following columns:

- subject
- body

A maximum of 40 tickets can be submitted in a single upload.

## Limitations

- Requires an active internet connection and Gemini API access.
- API usage is subject to rate limits and availability.
- Evaluation is based on a limited synthetic dataset.
- AI-generated replies require human review before sending.
- The current prototype does not include user authentication.

## Future Enhancements

- User authentication and role-based access
- Email integration
- Multilingual ticket classification
- Automatic ticket escalation
- Customer support chatbot integration
- Larger real-world evaluation datasets
- Integration with enterprise ticketing platforms

## Conclusion

The AI-Powered Customer Support Ticket Triage System demonstrates how artificial intelligence can automate customer complaint analysis, improve ticket routing and reduce manual support workload.

The system achieved 95% overall classification accuracy on its evaluation dataset and successfully recovered from temporary API failures.

## Developer

Jeevan Kumar R

B.E Information Science and Engineering

Ramaiah University
