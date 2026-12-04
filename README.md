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
- Check out [the blog](https://blog.getdbt.com/) for the latest news on dbt's development and best practices
## Project goals

- Simulate or ingest container telemetry such as temperature, humidity, and vibration.
- Validate and stream telemetry records.
- Store raw records for traceability.
- Transform records into clean, analytics-ready models.
- Calculate explainable spoilage risk and potential arbitrage measures.
- Present container-level risk and opportunity information in a dashboard.
- Test data quality and document assumptions.
## Intended users

The primary users are supply-chain, cold-chain, and logistics analysts who need to monitor perishable shipments and prioritize containers for review.

## End-to-end architecture

~~~text
Python IoT Simulator
        ↓ JSON telemetry
Apache Kafka: sensor-data topic
        ↓
Python Kafka consumer / ingestion
        ↓
Snowflake: ATMOSYNC_DB.RAW.SENSOR_DATA
        ↓
dbt staging and analytics models
        ↓
Snowflake analytics tables or views
        ↓
Apache Superset dashboard
The linked project repository describes Python, Apache Kafka, Snowflake, dbt, Apache Superset, SQL, Docker, Git, and GitHub as its core tools.



