
# 🚇 Metroflow

### IoT-Based Predictive Crowd Management and Integrated Mobility System

**Predict. Guide. Transform.**

## 🌐 Live Interactive Prototype

[Launch Metroflow V3](https://metroflow-riyadh.streamlit.app/)

## Project Overview

Metroflow is an IoT-based predictive crowd management and integrated mobility solution designed to improve the safety, efficiency, and passenger experience of Riyadh's public transportation network.

The system proposes a distributed network of IoT sensors across metro stations, trains, and buses to collect real-time occupancy and passenger movement data.

Artificial intelligence analyzes the collected data to predict congestion, while a decision support engine recommends practical operational solutions based on available transportation capacity.

The current interactive software prototype demonstrates these concepts using simulated data in a scenario inspired by KAFD Metro Station.

## Problem Statement

During peak hours and large-scale events, public transportation networks may experience:

- Platform congestion.
- Uneven passenger distribution.
- Uneven train carriage occupancy.
- Incoming trains with insufficient available capacity.
- Increased boarding and waiting times.
- Limited transportation alternatives.
- Potential passenger safety risks.

Passenger redistribution alone becomes insufficient when all platform zones and incoming trains are crowded.

Metroflow addresses this challenge through coordinated crowd management and integrated transportation alternatives.

## Proposed Solution

Metroflow combines IoT sensing, wireless communication, machine learning, and operational decision support.

The system recommends appropriate interventions according to congestion levels and available transportation capacity.

### Operational Solutions

| Scenario | Recommended Solution |
|---|---|
| Single zone congestion | Redistribute passengers |
| Uneven carriage occupancy | Guide passengers toward available carriages |
| Full station congestion | Regulate incoming passenger flow |
| Full incoming train | Organize waiting and verify capacity after alighting |
| Persistent train congestion | Recommend additional train services when feasible |
| Insufficient metro capacity | Recommend suitable alternative bus services |
| Exceptional passenger demand | Propose supplementary shuttle buses |
| Stale or unavailable sensor data | Suspend affected guidance and notify operators |

Safety-sensitive operational actions require operator approval.

## Proposed IoT Architecture

```mermaid
flowchart TD
    A[Station IoT Node] --> D[Wi-Fi and MQTT]
    B[Train IoT Node] --> D
    C[Bus IoT Node] --> D
    D --> E[Data Processing and Validation]
    E --> F[AI Congestion Prediction]
    F --> G[Decision Support Engine]
    G --> H[Operator Dashboard]
    H --> I[Operator Approval]
    I --> J[Passenger Guidance]
    I --> K[Gate Management Advisory]
    I --> L[Train Capacity Management]
    I --> M[Alternative Bus Services]
    J --> N[Continuous Feedback]
    K --> N
    L --> N
    M --> N
    N --> E
```

## Proposed IoT Nodes

### 1. Smart Station Node

- ESP32 microcontroller.
- IR break-beam passenger counting sensors.
- Passenger movement direction detection.
- Platform zone occupancy monitoring.
- Passenger arrival and departure rates.

### 2. Smart Train Node

- ESP32 microcontroller.
- Load cells with HX711 modules.
- Time-of-Flight presence sensor.
- Carriage occupancy estimation.
- Available passenger capacity estimation.

### 3. Smart Bus Node

- ESP32 microcontroller.
- Load cell with HX711 module.
- Time-of-Flight presence sensor.
- Bus occupancy estimation.
- Remaining passenger capacity estimation.

Bus service readiness and destination suitability require additional operator or transport service information.

The proposed weight-based sensors are intended for the physical demonstration model and require further validation for real-world passenger counting.

## IoT Communication Technologies

| Component | Proposed Technology |
|---|---|
| Microcontroller | ESP32 |
| Sensing | IR, Load Cell, ToF |
| Wireless Connectivity | Wi-Fi |
| Network Protocol | IP |
| Transport Protocol | TCP |
| Application Protocol | MQTT |
| Security | TLS and Device Authentication |
| Data Format | JSON |
| Data Processing | Python |
| Dashboard | Streamlit |

The physical sensor network and MQTT communication are planned integrations and are not yet connected to the current software prototype.

## Prototype V3 Features

- Integrated mobility control dashboard.
- Three simulated IoT nodes.
- Simulated IoT telemetry and JSON payloads.
- IoT node connection status monitoring.
- Three interactive platform zones.
- Adjustable passenger arrival and departure rates.
- Five-minute congestion prediction.
- Random Forest machine learning model.
- Color-coded congestion risk indicators.
- Independent simulated train carriage occupancy.
- Estimated carriage capacity after passenger alighting.
- Alternative bus availability and capacity monitoring.
- Bus readiness and destination suitability controls.
- Dynamic passenger routing recommendations.
- Interactive station flow map.
- Operational decision support.
- Operator approval mechanism.
- Unavailable destination handling.
- Simulated offline and stale IoT nodes.
- Safe upstream waiting area controls.
- Intervention comparison and simulated feedback.
- Upstream waiting and bus diversion indicators.

## Machine Learning

Metroflow uses a Random Forest Regressor to estimate future platform zone occupancy based on:

- Current occupancy.
- Passenger arrival rate.
- Passenger departure rate.

The prediction horizon is five minutes.

The displayed holdout Mean Absolute Error (MAE) is approximately **2.86 percentage points** on synthetic data.

This result does not represent validated performance under real metro operating conditions.

Operational recommendations also consider independently simulated train and bus capacity information.

## Simulation and Evaluation

The prototype supports configurable congestion scenarios, including:

- Normal operation.
- Single zone congestion.
- Full station congestion.
- Full incoming train.
- Alternative bus availability.
- Limited transportation capacity.
- Offline or stale IoT nodes.

### Evaluation Metrics

- Zone-minutes at or above the illustrative 80% occupancy threshold.
- Maximum platform zone occupancy.
- Upstream passenger waiting.
- Passenger diversions to alternative bus services.
- Comparison with and without approved interventions.

The current V3 interface has been deployed successfully.

Comprehensive V3 scenario testing and real-world validation remain pending.

All simulation results are illustrative and must not be interpreted as measured operational improvements.

## Continuous Feedback

The proposed system follows a continuous monitoring cycle:

1. Collect occupancy and passenger movement data.
2. Transmit data through the IoT network.
3. Validate and analyze incoming readings.
4. Predict potential congestion.
5. Recommend suitable operational interventions.
6. Obtain operator approval when required.
7. Monitor updated conditions and evaluate intervention effectiveness.

## Safety and Privacy

- Aggregate passenger counts instead of personal identification.
- Proposed MQTT communication secured using TLS.
- Proposed device authentication.
- Human-in-the-loop decision making.
- No automatic physical gate actuation.
- Capacity-aware passenger guidance.
- Unavailable destinations excluded from recommendations.
- Safe waiting area capacity considerations.
- Stale and offline sensor data handling.
- Standard station procedures as the operational fallback.

## Technologies

### Current Software Prototype

- Python
- Streamlit
- NumPy
- Pandas
- Scikit-learn
- Random Forest Regression
- Synthetic Data Simulation
- Interactive Data Visualization
- GitHub
- Streamlit Community Cloud

### Proposed Physical IoT Prototype

- ESP32
- IR Break-Beam Sensors
- Load Cells
- HX711 Amplifier Modules
- Time-of-Flight Sensors
- Wi-Fi
- MQTT
- JSON Telemetry
- Secure Device Communication

### Future Operational Integration

- Metro station monitoring systems.
- Train occupancy monitoring systems.
- Bus service and capacity information.
- Digital passenger information displays.
- Mobile passenger guidance.
- Station operator control systems.

## Innovation

Metroflow goes beyond conventional crowd monitoring by combining:

- Predictive congestion management.
- Distributed IoT data collection.
- Capacity-aware passenger redistribution.
- Coordinated station and train management.
- Alternative bus transportation recommendations.
- Human-supervised operational decisions.
- Continuous intervention evaluation.

Rather than simply detecting congestion, Metroflow aims to identify developing congestion and recommend practical solutions across multiple transportation modes.

## Expected Impact

- Reduced platform congestion.
- Improved passenger safety and comfort.
- More balanced passenger distribution.
- Better utilization of train capacity.
- Improved transportation coordination.
- Reduced boarding and waiting delays.
- Improved operational efficiency.
- More sustainable urban mobility.

These are expected benefits that require real-world validation.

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

- [x] Initial project concept
- [x] Synthetic passenger data simulation
- [x] Congestion prediction model
- [x] Passenger guidance mechanism
- [x] Interactive operator dashboard
- [x] Initial V2 simulation testing
- [x] Integrated mobility architecture design
- [x] Simulated IoT node monitoring
- [x] Train occupancy simulation
- [x] Bus capacity simulation
- [x] Expanded operational decision support
- [x] Metroflow V3 deployment
- [ ] Comprehensive V3 scenario testing
- [ ] Physical IoT prototype construction
- [ ] ESP32 sensor integration
- [ ] Live MQTT data transmission
- [ ] Real-world model validation
- [ ] Station pilot deployment
- [ ] Metro and bus operational integration

## Development Status

**Version:** V3 — Integrated Mobility Concept Prototype

Metroflow currently operates using simulated sensor readings and synthetic passenger data.

The software prototype is not connected to live IoT sensors, physical gates, Riyadh Metro, or Riyadh bus operational systems.

The proposed physical prototype will demonstrate real-time sensing, wireless data transmission, occupancy estimation, and continuous feedback.

Station layouts, capacity assumptions, congestion thresholds, and simulated interventions are illustrative and require validation before real-world deployment.

## Team

A multidisciplinary team combining expertise in:

- Computer Science
- Internet of Things
- Cybersecurity

## Competition

IoThon 2026

---

### Metroflow

**Predict. Guide. Transform.**

*Smarter Mobility. Better Journeys.*
