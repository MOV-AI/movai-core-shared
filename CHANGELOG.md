# Changelog

## v3.12.9
- [BP-1960](https://movai.atlassian.net/browse/BP-1960): Send alert activation and deactivation dates with a timezone offset
  - Add helper functions to get time with a given timezone

## v3.12.8
- [BP-1942](https://movai.atlassian.net/browse/BP-1942): Installing a new Slave updates manager Redis
  - `is_manager` uses `FLEET_ROLE`

## v3.12.7
- [BP-1829](https://movai.atlassian.net/browse/BP-1829): Refactor tools/backup.py
  - Move backup eceptions

## v3.12.6
- [BP-1882](https://movai.atlassian.net/browse/BP-1882): Remove dead code from migration from InfluxDB to Mimir/Loki

## v3.12.5
- [BP-1884](https://movai.atlassian.net/browse/BP-1884): Prevent transition failure
  - Add fallback flush to ZMQ to prevent messages from short-lived nodes from getting lost

## v3.12.4
- [BP-1780](https://movai.atlassian.net/browse/BP-1780): Fix notification handler installation

## v3.12.3
- [BP-1828](https://movai.atlassian.net/browse/BP-1828): Add featureflag to scope validations

## v3.12.2
- [BP-1780](https://movai.atlassian.net/browse/BP-1780): Add envvars for new metrics clients
  - Logger installs the new notifications handler for ui=True logs.
  - Removed `log_query`, `alert` and `base_query`, made obsolete by the enterprise telemetry clients.

## v3.12.1
- [BP-1733](https://movai.atlassian.net/browse/BP-1733): [New Logging/metric system] Stop redirecting logs/Alerts and metrics to message server and send to loki

## v3.12.0
- [BP-1680](https://movai.atlassian.net/browse/BP-1680): Add envvar `RAISE_FLOW_VALIDATION_ERRORS` to control whether flow validation errors should be raised or simply logged

## v3.11.1
- [BP-1704](https://movai.atlassian.net/browse/BP-1704): Optimize imports
  - Remove messages/__init__.py
  - Move LogsQuery to a separate file

## v3.11.0
- [BP-1673](https://movai.atlassian.net/browse/BP-1673): List mandatory ports based on Node type
  - Review ports nomenclature

## v3.10.1
- [BP-1693](https://movai.atlassian.net/browse/BP-1693): Add ROS2 ActionServer and ActionClient

## v3.10.0
- [BP-1651](https://movai.atlassian.net/browse/BP-1651): ROS2 - Enable ROS2 Node and Launch template creation

## v3.9.1
- [BP-1583](https://movai.atlassian.net/browse/BP-1583): Node didn't transition
  - Review logging to assist debug

## v3.9.0
- [BP-1471](https://movai.atlassian.net/browse/BP-1471): Create API to remove robot (Migrate old remove robot API)

## v3.8.0
- [BP-1545](https://movai.atlassian.net/browse/BP-1545): Remove old Alerts implementation

## v3.7.0
- [BP-1518](https://movai.atlassian.net/browse/BP-1518): Create alerts history API
  - Introduce BaseQuery and AlertQuery

## v3.6.0
- [BP-1521](https://movai.atlassian.net/browse/BP-1521): Logic to activate and deactivate alert
- [BP-1520](https://movai.atlassian.net/browse/BP-1520): Deactivate alerts on start / stop flow

## v3.5.0
- [BP-1462](https://movai.atlassian.net/browse/BP-1462): Translation implementation
  - Support log arguments
- Add pylint

## v3.4.0
- [BP-1463](https://movai.atlassian.net/browse/BP-1463): Move scope constants to dal

## v3.3.2
- [BP-1412](https://movai.atlassian.net/browse/BP-1412): Connect to Master if Slave is not defined
  - Updated `REDIS_SLAVE_HOST` and `REDIS_SLAVE_PORT` to default to `REDIS_MASTER_HOST` and `REDIS_MASTER_PORT` respectively, reproducing the behavior from the DAL.

## v3.3.1
- [BP-1461](https://movai.atlassian.net/browse/BP-1461): Missing logs fleetboard in a fleet system - 2.4
  - Add `UI_LOG_TAG` const

## v3.3.0
- [BP-1354](https://movai.atlassian.net/browse/BP-1354): Add db_name to MetricQueryData

## v3.2.0
- [BP-1354](https://movai.atlassian.net/browse/BP-1354): Transitions metrics to influxdb

## v3.1.2
- Revert of [DP-1798](https://movai.atlassian.net/browse/DP-1798): Docker exception when using quickstart
- [DP-1798](https://movai.atlassian.net/browse/DP-1798): Docker exception when using quickstart

## v3.1.1
- [BP-1381](https://movai.atlassian.net/browse/BP-1381): User creation logs are not present in backend logs making

## v3.1.0
- New release line for EE 2.4.4

## v3.0.4
- [BP-1399](https://movai.atlassian.net/browse/BP-1399): Format code

## v3.0.3
- [BP-1388](https://movai.atlassian.net/browse/BP-1388): Exception when starting node via tree view on a member

## v3.0.2
- [BP-1262]((https://movai.atlassian.net/browse/BP-1262): Small codebase improvements

## v3.0.1
- [BP-1340](https://movai.atlassian.net/browse/BP-1340): Migrate movai-core-shared to py-workflow@v2

## v3.0.0 (same as v2.5.0.20)
- [BP-1313](https://movai.atlassian.net/browse/BP-1313): Move development to main branch
