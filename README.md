@@ -1,2 +1,15 @@
# AtmoSync-MicroClimate-Analytics-
Infotact Data Analytics Internship - AtmoSync Project
Welcome to your new dbt project!

### Using the starter project

Try running the following commands:
- dbt run
- dbt test


### Resources:
- Learn more about dbt [in the docs](https://docs.getdbt.com/docs/introduction)
- Check out [Discourse](https://discourse.getdbt.com/) for commonly asked questions and answers
- Join the [chat](https://community.getdbt.com/) on Slack for live discussions and support
- Find [dbt events](https://events.getdbt.com) near you
- Check out [the blog](https://blog.getdbt.com/) for the latest news on dbt's development and best practices.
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
Planned Architecture

| Component | Planned role |
| --- | --- |
| Python IoT simulator | Generate mock container readings for temperature, humidity, and vibration. |
| Apache Kafka | Ingest and stream telemetry events. |
| Snowflake | Store raw sensor events and historical commodity pricing data. |
| dbt | Clean and model telemetry, estimate spoilage degradation, and calculate preliminary arbitrage margins. |
| Apache Superset | Present container health, spoilage risk, and potential market opportunities in dashboards.
### Data Flow

```text
Mock IoT sensors → Kafka → Snowflake raw data → dbt models → Superset dashboards
                                                     ↑
                                      Commodity pricing and shipment data
2. Generate sensor telemetry

Create a Python simulator that periodically emits one record per container. Include:

- Container ID
- Event timestamp
- Temperature
- Humidity
- Vibration
- Container status
- Validation status





