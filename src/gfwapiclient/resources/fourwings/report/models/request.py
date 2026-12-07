"""Global Fishing Watch (GFW) API Python Client - 4Wings Report API Request Models."""

from enum import Enum
from typing import ClassVar, Final, List, Optional

from pydantic import Field

from gfwapiclient.base.models import GeoJson, Region, RegionDataset
from gfwapiclient.http.models import RequestBody, RequestParams


__all__ = ["FourWingsReportBody", "FourWingsReportParams"]


FOURWINGS_REPORT_REQUEST_BODY_VALIDATION_ERROR_MESSAGE: Final[str] = (
    "4Wings report request body validation failed."
)

FOURWINGS_REPORT_REQUEST_PARAMS_VALIDATION_ERROR_MESSAGE: Final[str] = (
    "4Wings report request params validation failed."
)

FOURWINGS_REPORT_REQUEST_PARAM_VALIDATION_ERROR_MESSAGE: Final[str] = (
    f"{FOURWINGS_REPORT_REQUEST_PARAMS_VALIDATION_ERROR_MESSAGE} `start_date` or `end_date` has an invalid format or missing. Use date objects or strings in 'YYYY-MM-DD' format."
)


class FourWingsReportFormat(str, Enum):
    """4Wings report result format.

    For more details on the 4Wings API supported report result formats, please refer to
    the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#parameters-query

    Attributes:
        JSON (str):
            JSON (JavaScript Object Notation) result format.
    """

    JSON = "JSON"


class FourWingsReportSpatialResolution(str, Enum):
    """4Wings report spatial resolution.

    For more details on the 4Wings API supported report spatial resolutions, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#parameters-query

    Attributes:
        LOW (str):
            Coarse resolution (~10th degree).

        HIGH (str):
            Fine resolution (~100th degree).
    """

    LOW = "LOW"
    HIGH = "HIGH"


class FourWingsReportGroupBy(str, Enum):
    """4Wings report grouped by criteria.

    For more details on the 4Wings API supported report grouped by criteria, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#parameters-query

    Attributes:
        VESSEL_ID (str):
            Group by vessel ID.

        FLAG (str):
            Group by vessel flag.

        GEARTYPE (str):
            Group by gear type.

        FLAGANDGEARTYPE (str):
            Group by both flag and gear type.

        MMSI (str):
            Group by MMSI (Maritime Mobile Service Identity).
    """

    VESSEL_ID = "VESSEL_ID"
    FLAG = "FLAG"
    GEARTYPE = "GEARTYPE"
    FLAGANDGEARTYPE = "FLAGANDGEARTYPE"
    MMSI = "MMSI"


class FourWingsReportTemporalResolution(str, Enum):
    """4Wings report temporal resolution.

    For more details on the 4Wings API supported report temporal resolutions, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#parameters-query

    Attributes:
        HOURLY (str):
            Aggregate by hour.

        DAILY (str):
            Aggregate by day.

        MONTHLY (str):
            Aggregate by month.

        YEARLY (str):
            Aggregate by year.

        ENTIRE (str):
            Aggregate over the entire time period.
    """

    HOURLY = "HOURLY"
    DAILY = "DAILY"
    MONTHLY = "MONTHLY"
    YEARLY = "YEARLY"
    ENTIRE = "ENTIRE"


class FourWingsReportBufferOperation(str, Enum):
    """4Wings report buffer operation.

    For more details on the 4Wings API supported report buffer operations, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#request-body

    Attributes:
        DIFFERENCE (str):
            Compute the difference between geometries.

        DISSOLVE (str):
            Merge geometries into a single shape.
    """

    DIFFERENCE = "DIFFERENCE"
    DISSOLVE = "DISSOLVE"


class FourWingsReportBufferUnit(str, Enum):
    """4Wings report buffer value unit.

    For more details on the 4Wings API supported report buffer value units, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#request-body

    Attributes:
        MILES (str):
            Miles.

        NAUTICALMILES (str):
            Nautical miles.

        KILOMETERS (str):
            Kilometers.

        RADIANS (str):
            Radians.

        DEGREES (str):
            Degrees.
    """

    MILES = "MILES"
    NAUTICALMILES = "NAUTICALMILES"
    KILOMETERS = "KILOMETERS"
    RADIANS = "RADIANS"
    DEGREES = "DEGREES"


class FourWingsReportDataset(str, Enum):
    """4Wings report dataset.

    For more details about the 4Wings API supported datasets, dataset versioning,
    and data caveats, refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings#supported-datasets

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/key-concepts#api-dataset

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats

    **Important:**

    We recommend using the `latest` dataset alias to ensure access
    to the latest data improvements. When requesting a dataset using
    the `latest` alias, the API returns the resolved, specific dataset
    version in the `x-datasets` response header. This allows callers
    to identify the exact dataset version used to generate the response.

    For reproducibility, callers may alternatively request a specific
    dataset version using its corresponding version tag.

    Attributes:
        FISHING_EFFORT_LATEST (str):
            The latest version of the public global fishing activity dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#apparent-fishing-activity

        FISHING_EFFORT_V5_0 (str):
            Version 5.0 of the public global fishing activity dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#apparent-fishing-activity

        FISHING_EFFORT_V4_0 (str):
            Version 4.0 of the public global fishing activity dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#apparent-fishing-activity

        FISHING_EFFORT_V3_0 (str):
            Version 3.0 of the public global fishing activity dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#apparent-fishing-activity

        PRESENCE_LATEST (str):
            The latest version of the public global vessel presence dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#ais-vessel-presence-caveats

        PRESENCE_V5_0 (str):
            Version 5.0 of the public global vessel presence dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#ais-vessel-presence-caveats

        PRESENCE_V4_0 (str):
            Version 4.0 of the public global vessel presence dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#ais-vessel-presence-caveats

        PRESENCE_V3_0 (str):
            Version 3.0 of the public global vessel presence dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#ais-vessel-presence-caveats

        SAR_PRESENCE_LATEST (str):
            The latest version of the public global SAR presence dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#sar-vessel-detections-data-caveats

        SAR_PRESENCE_V5_0 (str):
            Version 5.0 of the public global SAR presence dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#sar-vessel-detections-data-caveats

        SAR_PRESENCE_V4_0 (str):
            Version 4.0 of the public global SAR presence dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#sar-vessel-detections-data-caveats

        SAR_PRESENCE_V3_0 (str):
            Version 3.0 of the public global SAR presence dataset.
            See data caveats: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats#sar-vessel-detections-data-caveats
    """

    FISHING_EFFORT_LATEST = "public-global-fishing-effort:latest"
    FISHING_EFFORT_V5_0 = "public-global-fishing-effort:v5.0"
    FISHING_EFFORT_V4_0 = "public-global-fishing-effort:v4.0"
    FISHING_EFFORT_V3_0 = "public-global-fishing-effort:v3.0"

    PRESENCE_LATEST = "public-global-presence:latest"
    PRESENCE_V5_0 = "public-global-presence:v5.0"
    PRESENCE_V4_0 = "public-global-presence:v4.0"
    PRESENCE_V3_0 = "public-global-presence:v3.0"

    SAR_PRESENCE_LATEST = "public-global-sar-presence:latest"
    SAR_PRESENCE_V5_0 = "public-global-sar-presence:v5.0"
    SAR_PRESENCE_V4_0 = "public-global-sar-presence:v4.0"
    SAR_PRESENCE_V3_0 = "public-global-sar-presence:v3.0"


class FourWingsGeometry(GeoJson):
    """4Wings report GeoJSON-like geometry input.

    Represents a GeoJSON-compatible area of interest used for filtering report data.

    For more details on the 4Wings API supported report geojson/geometries, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#request-body
    """

    pass


class FourWingsReportRegion(Region):
    """4Wings report region of interest.

    Represents a predefined region of interest used for filtering 4Wings report data.

    For more details on the 4Wings API supported report regions, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#request-body

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/reference-data#regions

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/datasets/regions

    Attributes:
        dataset (Optional[RegionDataset]):
            Dataset containing the region.

        id (Optional[str]):
            Region identifier (ID).

        buffer_operation (Optional[FourWingsReportBufferOperation]):
            Operation to apply on buffer geometry.

        buffer_unit (Optional[FourWingsReportBufferUnit]):
            Unit used for buffer distance.

        buffer_value (Optional[str]):
            Value for the buffer distance.
    """

    dataset: Optional[RegionDataset] = Field(None, alias="dataset")
    buffer_operation: Optional[FourWingsReportBufferOperation] = Field(
        None, alias="bufferOperation"
    )
    buffer_unit: Optional[FourWingsReportBufferUnit] = Field(None, alias="bufferUnit")
    buffer_value: Optional[str] = Field(None, alias="bufferValue")


class FourWingsReportParams(RequestParams):
    """4Wings report request parameters.

    Represents the query parameters for the 4Wings report request.

    For more details on the 4Wings API supported report request parameters, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#parameters-query

    Attributes:
        spatial_resolution (Optional[FourWingsReportSpatialResolution]):
            Spatial resolution of the report.

        format (Optional[FourWingsReportFormat]):
            Report result format.

        group_by (Optional[FourWingsReportGroupBy]):
            Grouping criteria for the report.

        temporal_resolution (Optional[FourWingsReportTemporalResolution]):
            Temporal resolution of the report.

        datasets (Optional[List[FourWingsReportDataset]]):
            Datasets that will be used to create the report.

        filters (Optional[List[str]]):
            Filters to apply to the report datasets.

        date_range (Optional[str]):
            Start date and end date to filter the data as a comma-separated string
            in `"YYYY-MM-DD,YYYY-MM-DD"` format.

        spatial_aggregation (Optional[bool]):
            Whether to spatially aggregate the report.

        distance_from_port_km (Optional[int]):
            Minimum distance from ports and anchorages.
            ENUM values: 0, 1, 2, 3, 4, 5 (kilometers).
            Applies only to fishing activity dataset.
            Defaults to `3` kilometers to reduce overestimation near ports.
    """

    indexed_fields: ClassVar[Optional[List[str]]] = ["datasets", "filters"]

    spatial_resolution: Optional[FourWingsReportSpatialResolution] = Field(
        FourWingsReportSpatialResolution.HIGH, alias="spatial-resolution"
    )
    format: Optional[FourWingsReportFormat] = Field(
        FourWingsReportFormat.JSON, alias="format"
    )
    group_by: Optional[FourWingsReportGroupBy] = Field(None, alias="group-by")
    temporal_resolution: Optional[FourWingsReportTemporalResolution] = Field(
        FourWingsReportTemporalResolution.HOURLY, alias="temporal-resolution"
    )
    datasets: Optional[List[FourWingsReportDataset]] = Field(
        [FourWingsReportDataset.FISHING_EFFORT_LATEST], alias="datasets"
    )
    filters: Optional[List[str]] = Field(None, alias="filters")
    date_range: Optional[str] = Field(None, alias="date-range")
    spatial_aggregation: Optional[bool] = Field(None, alias="spatial-aggregation")
    distance_from_port_km: Optional[int] = Field(
        None, alias="distance_from_port_km", ge=0
    )


class FourWingsReportBody(RequestBody):
    """4Wings report request body.

    Represents the request body for the 4Wings report request.

    For more details on the 4Wings API supported report request body, please
    refer to the official Global Fishing Watch API documentation:

    See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/4wings/report#request-body

    Attributes:
        geojson (Optional[GeoJson]):
            Custom GeoJSON geometry to filter the report.

        region (Optional[FourWingsReportRegion]):
            Predefined region information to filter the report.
    """

    geojson: Optional[GeoJson] = Field(None, alias="geojson")
    region: Optional[FourWingsReportRegion] = Field(None, alias="region")
