AtmoSync: Micro-Climate Arbitrage Analytics

AtmoSync is a proposed analytics platform for monitoring the condition of perishable agricultural goods in transit. It combines container-level IoT telemetry with commodity pricing to help traders identify spoilage risk and evaluate whether rerouting a shipment could protect its value.

> **Project status:** This repository currently contains the project overview and development plan. Treat the modules and milestones below as planned unless implementation is added and verified.

## Problem

Traditional supply-chain analytics often rely on standard transit times and broad weather forecasts. These can miss rapid, hyper-local changes inside a specific shipping container. A temperature or humidity excursion may accelerate the deterioration of produce before it reaches its destination.

## Proposed Use Case

A trader monitors a shipment of avocados. AtmoSync detects that the container's internal temperature has drifted, estimates the resulting spoilage risk, and compares expected sale value across destinations. If a nearer secondary market offers a better risk-adjusted return after rerouting costs, the system alerts the trader to consider redirecting the shipment before quality falls below acceptable thresholds.

The term **spoilage arbitrage** refers here to evaluating price differences between markets while accounting for the time-sensitive quality and logistics costs of perishable goods.

## Planned Architecture

| Component | Planned role |
| --- | --- |
| Python IoT simulator | Generate mock container readings for temperature, humidity, and vibration. |
| Apache Kafka | Ingest and stream telemetry events. |
| Snowflake | Store raw sensor events and historical commodity pricing data. |
| dbt | Clean and model telemetry, estimate spoilage degradation, and calculate preliminary arbitrage margins. |
| Apache Superset | Present container health, spoilage risk, and potential market opportunities in dashboards. |

### Data Flow

```text
Mock IoT sensors → Kafka → Snowflake raw data → dbt models → Superset dashboards
                                                     ↑
                                      Commodity pricing and shipment data
```

## Development Plan

### Week 1 — Ingestion and BI Foundations

- Build a Python simulator for container telemetry.
- Set up Kafka topics and stream events into Snowflake raw tables.
- Deploy Apache Superset and connect it to Snowflake.
- Configure dashboard user roles.

### Week 2 — Data Quality and Initial Monitoring

- Validate incoming events and handle missing, duplicate, or out-of-range readings.
- Add shipment and commodity reference data.
- Create dbt staging models for telemetry and shipment details.
- Build an initial container-health dashboard with trend views and threshold alerts.

### Week 3 — Spoilage Risk and Arbitrage Analysis

- Link sensor readings to shipments and commodities.
- Add preliminary, commodity-specific spoilage risk indicators based on exposure conditions.
- Compare estimated remaining quality with prices in possible destination markets.
- Include estimated rerouting costs in preliminary value calculations.
- Display potential rerouting opportunities in the dashboard.

## Current Dashboard Notes

A supplied Excel dashboard workbook contains a formula-driven microclimate telemetry dashboard using sample environmental readings across 30 stations. Its fields include temperature, humidity, wind, solar radiation, precipitation, air pressure, and vegetation index (NDVI).

That workbook is useful as an environmental dashboard prototype, but it does not yet demonstrate AtmoSync's shipment-level use case: it contains no container or shipment records, commodity quality model, destination-market price feed, or rerouting-value calculation. The saved workbook's formula cells should also be recalculated in Excel before presenting KPI values.

## Success Criteria

- Telemetry can be ingested and associated with the correct container and shipment.
- Data-quality issues are visible and handled consistently.
- Spoilage-risk estimates use documented, commodity-appropriate assumptions.
- Market comparisons include relevant logistics costs and estimated remaining quality.
- Dashboard alerts are traceable to the underlying readings and model assumptions.

## Success Criteria

- Telemetry can be ingested and associated with the correct container and shipment.
- Data-quality issues are visible and handled consistently.
- Spoilage-risk estimates use documented, commodity-appropriate assumptions.
- Market comparisons include relevant logistics costs and estimated remaining quality.
- Dashboard alerts are traceable to the underlying readings and model assumptions.







