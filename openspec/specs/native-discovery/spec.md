# native-discovery Specification

## Purpose
Allow native players to request localized catalog metadata and apply their content filters to recommendations.

## Requirements

### Requirement: Localized discovery
The catalog SHALL accept a validated optional catalog_language per request and preserve positive adult and blocklist flags in summaries and availability respectively.
#### Scenario: Native profile
- **WHEN** an authenticated client requests home in de-DE
- **THEN** catalog metadata uses de-DE without changing server settings
#### Scenario: Blocked title
- **WHEN** Seerr reports media status 6
- **THEN** batch availability carries a blocklisted flag
