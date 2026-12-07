## v1.5.0 (2026-12-07)

### Feat

- **vessels**: add support for v3.0 vessel identity dataset
- **fourwings**: add support for v3.0 report datasets
- **events**: add support for v3.0 and v3.1 event datasets
- **fourwings**: add support for versioned report datasets
- **events**: add support for versioned event datasets
- **bulk-downloads**: add support for versioned fixed infrastructure data datasets
- **vessels**: add support for versioned vessel identity datasets
- **insights**: add support for longline set event insights
- **bulk-downloads**: add dataset filtering to get all bulk reports
- **bulk-downloads**: expose dataset filtering and tracking on bulk reports
- **events**: introduce EventResult base class and utility properties
- **fourwings**: add utility properties to FourWingsReportResult
- **vessels**: add matched transmission dates and improve matched vessel ids to Result
- **http**: add flat_map utility to Result
- **vessels**: introduce VesselResult base class and vessel_ids property
- **http**: add collection and mapping utilities to Result
- **datasets**: add GeoJson support for SAR fixed infrastructure API endpoint
- unify GeoJson usage across resources
- **core**: add GeoJson to_geometry helper and expand geometry test fixtures
- **core**: add unified GeoJson source parsing, validation, and protocol support
- **core**: expand GeoJson model to support GeometryCollection
- **insights**: improve insights API models, request handling, and documentation
- **http**: add lazy iteration and improve predicate-based filter and find
- **insights**: extend vessel identity response models with FLAG and MOU support
- **insights**: add new vessel identity insight types
- **events**: normalize GeoJSON input using GeoJson model
- **fourwings**: normalize GeoJSON input using GeoJson model
- **bulk-downloads**: normalize GeoJSON input using GeoJson model
- **core**: add GeoJson model for custom regions of interest
- **references**: add field filters for EEZ, MPA, and RFMO regions endpoints
- **http**: add predicate-based find method to Result
- **http**: add predicate-based filter method to Result
- **core**: add Region model and RegionDataset enum
- **references**: enhance regions models, fixtures, and documentation

### Refactor

- **http**: validate Result __add__ iterable items
- support Region usage across resources and loosen kwargs typing
- **http**: optimize Result length checking and return NotImplemented in __add__
- **http**: replace Result extend with immutable __add__ method
- **events**: migrate geojson handling to only Geometry model
- **bulk-downloads**: migrate geojson handling to only Geometry model
- unify region request models and expand caveats docstrings
- **references**: unify region items with Region base model

## v1.4.0 (2026-01-13)

### Feat

- **bulk-downloads**: implement bulk report query API endpoints and models
- **bulk-downloads**: implement bulk report API endpoints
- **bulk-downloads**: implement bulk report file API endpoints and models
- **bulk-downloads**: implement bulk report list API endpoints and models
- **bulk-downloads**: implement bulk report detail API endpoints and models
- **bulk-downloads**: implement bulk report create API endpoints and models
- **bulk-downloads**: add base request and response models for Bulk Download API

### Fix

- **bulk-downloads**: correct typehints in docstrings

## v1.3.0 (2025-09-17)

### Feat

- **fourwings**: add `distance_from_port_km` param to report requests

### Refactor

- **events**: remove `gap_intentional_disabling` parameter from requests and tests

## v1.2.0 (2025-09-02)

### Feat

- **fourwings**: add methods to create AIS and SAR presence reports
- **fourwings**: support AIS vessel presence dataset in create report API

## v1.1.0 (2025-06-08)

### Feat

- add support for Python 3.11
- **datasets**: implement get SAR fixed infrastructure API endpoint

## v1.0.1 (2025-04-11)

### Feat

- **events**: implement get events and get events stats API endpoints
- **vessels**: implement search and get by ids API endpoints
- **fourwings**: implement report API endpoints and models
- **insights**: implement vessel insights API endpoints and models
- **client**: implement and test Client
- **references**: implement regions API endpoints and models
- **http**: add abstract request method in abstract base class for API endpoints
- **http**: implement and test base endpoints and resource
- **exceptions**: implement and test HTTP exception handling and hierarchy
- **exceptions**: implement and test model validation error hierarchy
- add version metadata file and integrate with commitizen
- **http**: add base HTTP request parameters, body and response models
- **http**: enhance authentication and default headers
- **exceptions**: enhance GFWError with __str__ and __repr__
- **http**: add `HttpClient` and base `GFWError` for error handling
- **core**: introduce `BaseModel` for domain data models

### Refactor

- **fourwings**: rename get_report to create_report
- **exceptions**: define GFWAPIClientError default error message a constant
- **exceptions**: rename `GFWError` to `GFWAPIClientError`
- **http**: rename `HttpClient` to `HTTPClient`
