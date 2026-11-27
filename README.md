
# 🚇 Metroflow

### Predictive Crowd Management for Riyadh Metro

**Predict. Guide. Balance.**

## 🌐 Live Interactive Prototype

[Launch Metroflow V2](https://metroflow-riyadh.streamlit.app/)

## Project Overview

Metroflow is an AI and IoT-based predictive crowd management solution designed to anticipate congestion, optimize passenger distribution, and improve the passenger experience across Riyadh Metro stations.

The current prototype demonstrates a simulated crowd management scenario inspired by KAFD Metro Station.

## Problem Statement

During peak hours, uneven passenger distribution can lead to:

- Platform congestion.
- Uneven carriage occupancy.
- Increased boarding delays.
- Reduced passenger comfort.
- Potential safety risks.

## Proposed Solution

Metroflow combines IoT sensing, machine learning, and intelligent decision support to predict congestion before it occurs and recommend alternative passenger routes.

## System Architecture

```mermaid
flowchart TD
    A[IoT People Counting Sensors] --> B[Edge Gateway]
    B --> C[Data Processing]
    C --> D[ML Congestion Prediction]
    D --> E[Decision Support Engine]
    E --> F[Operator Dashboard]
    E --> G[Passenger Guidance]
    E --> H[Gate Management Advisory]
```

## Prototype V2 Features

- Interactive smart crowd control dashboard.
- Three simulated platform zones.
- Adjustable passenger arrival and departure rates.
- Five-minute congestion prediction.
- Machine learning model using synthetic data.
- Color-coded congestion risk indicators.
- Dynamic passenger routing recommendations.
- Interactive station flow map.
- Illustrative carriage demand visualization.
- Operator approval mechanism.
- Unavailable destination handling.
- Stale sensor data handling.
- Scenario comparison with and without guidance.

## Machine Learning

The prototype uses a machine learning model to estimate future zone occupancy based on:

- Current occupancy.
- Passenger arrival rate.
- Passenger departure rate.

The prediction horizon is five minutes.

The observed holdout Mean Absolute Error (MAE) is approximately **2.86 percentage points** on synthetic data.

This result does not represent validated performance under real metro operating conditions.

## Prototype Testing Results

The following results were observed during interactive simulation testing.

| Test Scenario | Without Guidance | With Guidance |
|---|---:|---:|
| Peak-hour congestion | 5 | 0 |
| Alternative destination unavailable | 5 | 2 |
| Stale sensor data | 5 | 5 |

Metric: zone-minutes at or above the illustrative 80% occupancy threshold.

### Key Findings

- Peak-hour scenario: 100% reduction in above-threshold zone-minutes during the tested simulation.
- Unavailable destination scenario: 60% reduction in the tested simulation.
- Stale data scenario: automated guidance is suspended.
- Operator approval is required to simulate the application of guidance.

These results demonstrate the concept under selected synthetic scenarios and are not field-validated outcomes.

## Safety and Privacy

- Aggregate passenger counts instead of personal identification.
- Proposed secure IoT communication using MQTT over TLS.
- Human-in-the-loop decision making.
- No automatic physical gate actuation.
- Unavailable destinations excluded from recommendations.
- Guidance suspended when sensor data is stale.
- Standard station procedures remain the fallback.

## Technologies

### Current Prototype

- Python
- Streamlit
- Machine Learning
- Synthetic Data Simulation
- Interactive Data Visualization
- GitHub
- Streamlit Community Cloud

### Proposed Future Integration

- IoT People Counting Sensors
- Edge Computing
- MQTT over TLS
- Cloud Analytics
- Digital Passenger Information Displays
- Mobile Passenger Guidance

## Expected Impact

- Reduced platform congestion.
- Improved passenger safety and comfort.
- More balanced passenger distribution.
- Improved operational efficiency.
- Reduced boarding delays.
- Data-driven crowd management.

## Repository Structure

- `app.py` — Interactive prototype and simulation logic.
- `requirements.txt` — Python dependencies.
- `README.md` — Project documentation.

## Run Locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Development Roadmap

- [x] Concept and system architecture
- [x] Synthetic passenger data simulation
- [x] Congestion prediction model
- [x] Passenger guidance mechanism
- [x] Interactive operator dashboard
- [x] Prototype deployment
- [x] Initial simulation testing
- [ ] Physical IoT sensor integration
- [ ] Real-world model validation
- [ ] Station pilot deployment

## Development Status

**Version:** V2 — Interactive Concept Prototype

Metroflow currently operates using synthetic simulation data. It is not connected to live sensors, physical gates, or Riyadh Metro operational systems.

The station layout, capacity assumptions, and congestion thresholds are illustrative and require validation before real-world deployment.

## Team

A multidisciplinary team combining expertise in:

- Computer Science
- Internet of Things
- Cybersecurity

## Competition

IoThon 2026

---

**Metroflow | Smarter Crowds, Smoother Rides.**
