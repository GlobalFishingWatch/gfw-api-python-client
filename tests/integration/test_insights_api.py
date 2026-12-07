"""Integration tests for the `gfwapiclient` Insights API.

These tests verify the functionality of the `InsightResource` within the `gfwapiclient` library,
ensuring that vessel insights data can be retrieved correctly for various insight types.

For detailed information about the Insights API, please refer to the official
Global Fishing Watch API documentation:

See: https://globalfishingwatch.org/our-apis/documentation/docs/v3/insights
"""

from typing import Union, cast

import pandas as pd
import pytest

import gfwapiclient as gfw

from gfwapiclient.resources.insights.models.response import (
    VesselInsightItem,
    VesselInsightResult,
)
from gfwapiclient.resources.vessels.base.models.request import VesselDataset


@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_fishing_events(
    gfw_client: gfw.Client,
) -> None:
    """Test getting vessel insights related to apparent fishing events.

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for a specific vessel related to apparent fishing activity within a given
    date range. It checks the structure and content of the returned data,
    ensuring it's a valid `VesselInsightResult` and that the data can be
    converted to a pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=["FISHING"],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            "785101812-2127-e5d2-e8bf-7152c5259f5f",
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.apparent_fishing is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())


@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_ais_off_events(
    gfw_client: gfw.Client,
) -> None:
    """Test getting vessel insights related to AIS off/disabling events (gaps).

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for a specific vessel related to AIS off/disabling events (gaps) within a
    given date range. It checks the structure and content of the returned data,
    ensuring it's a valid `VesselInsightResult` and that the data can be
    converted to a pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=["GAP"],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            "2339c52c3-3a84-1603-f968-d8890f23e1ed",
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.gap is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())


@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_ais_coverage_events(
    gfw_client: gfw.Client,
) -> None:
    """Test getting vessel insights related to related to AIS coverage events.

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for a specific vessel related to AIS coverage events within a
    given date range. It checks the structure and content of the returned data,
    ensuring it's a valid `VesselInsightResult` and that the data can be
    converted to a pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=["COVERAGE"],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            "2339c52c3-3a84-1603-f968-d8890f23e1ed",
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.coverage is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())


@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_longline_set_events(
    gfw_client: gfw.Client,
) -> None:
    """Test getting vessel insights related to apparent longline set events.

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for a specific vessel related to apparent longline set events within
    a given date range. It checks the structure and content of the returned data,
    ensuring it's a valid `VesselInsightResult` and that the data can be
    converted to a pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=["LONGLINE-SETS"],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            "2339c52c3-3a84-1603-f968-d8890f23e1ed",
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.apparent_longline_set_events is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())


@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_iuu_list(
    gfw_client: gfw.Client,
) -> None:
    """Test getting vessel insights related to being listed in the IUU list.

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for a specific vessel related to its presence on an IUU (Illegal,
    Unreported, and Unregulated) vessel list within a given date range.
    It checks the structure and content of the returned data, ensuring it's a
    valid `VesselInsightResult` and that the data can be converted to a
    pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=["VESSEL-IDENTITY-IUU-VESSEL-LIST"],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            "2d26aa452-2d4f-4cae-2ec4-377f85e88dcb",
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.vessel_identity is not None
    assert data.vessel_identity.iuu_vessel_list is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())


@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_flag_changes(
    gfw_client: gfw.Client,
) -> None:
    """Test getting vessel insights related to flag changes.

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for a specific vessel related to its flag changes within a given date range.
    It checks the structure and content of the returned data, ensuring it's a
    valid `VesselInsightResult` and that the data can be converted to a
    pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=["VESSEL-IDENTITY-FLAG-CHANGES"],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            "2d26aa452-2d4f-4cae-2ec4-377f85e88dcb",
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.vessel_identity is not None
    assert data.vessel_identity.flag_changes is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())


@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_mou_list(
    gfw_client: gfw.Client,
) -> None:
    """Test getting vessel insights related to to being listed in the MOU list.

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for a specific vessel related to its flag state presence under the
    Tokyo/Paris MOU black or grey lists within a given date range.
    It checks the structure and content of the returned data, ensuring it's a
    valid `VesselInsightResult` and that the data can be converted to a
    pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=["VESSEL-IDENTITY-MOU-LIST"],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            "785101812-2127-e5d2-e8bf-7152c5259f5f",
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.vessel_identity is not None
    assert data.vessel_identity.mou_list is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())


@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_multiple_insight_types(
    gfw_client: gfw.Client,
) -> None:
    """Test getting vessel insights for multiple insight types.

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for multiple vessels, insight types and within a given date range.
    It checks the structure and content of the returned data,
    ensuring it's a valid `VesselInsightResult` and that the data can be
    converted to a pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=[
            "COVERAGE",
            "FISHING",
            "GAP",
            "LONGLINE-SETS",
            "VESSEL-IDENTITY-FLAG-CHANGES",
            "VESSEL-IDENTITY-IUU-VESSEL-LIST",
            "VESSEL-IDENTITY-MOU-LIST",
        ],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            "785101812-2127-e5d2-e8bf-7152c5259f5f",
            "2339c52c3-3a84-1603-f968-d8890f23e1ed",
            "2d26aa452-2d4f-4cae-2ec4-377f85e88dcb",
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.apparent_fishing is not None
    assert data.gap is not None
    assert data.coverage is not None
    assert data.apparent_longline_set_events is not None
    assert data.vessel_identity is not None
    assert data.vessel_identity.iuu_vessel_list is not None
    assert data.vessel_identity.flag_changes is not None
    assert data.vessel_identity.mou_list is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())


@pytest.mark.parametrize(
    "dataset_id",
    [
        VesselDataset.VESSEL_IDENTITY_LATEST,
        VesselDataset.VESSEL_IDENTITY_V5_0,
        VesselDataset.VESSEL_IDENTITY_V4_0,
        VesselDataset.VESSEL_IDENTITY_V3_0,
    ],
)
@pytest.mark.integration
@pytest.mark.asyncio
async def test_insights_get_vessel_insights_get_insights_for_multiple_insight_types_and_datasets(
    gfw_client: gfw.Client,
    dataset_id: Union[str, VesselDataset],
) -> None:
    """Test getting multiple vessel insight types across dataset versions.

    This test verifies that the `get_vessel_insights` method correctly retrieves
    insights for multiple vessels, insight types, and using different
    vessel identity dataset versions within a given date range.
    It checks the structure and content of the returned data,
    ensuring it's a valid `VesselInsightResult` and that the data can be
    converted to a pandas DataFrame.
    """
    result: VesselInsightResult = await gfw_client.insights.get_vessel_insights(
        includes=[
            "COVERAGE",
            "FISHING",
            "GAP",
            "LONGLINE-SETS",
            "VESSEL-IDENTITY-FLAG-CHANGES",
            "VESSEL-IDENTITY-IUU-VESSEL-LIST",
            "VESSEL-IDENTITY-MOU-LIST",
        ],
        start_date="2020-01-01",
        end_date="2025-03-03",
        vessels=[
            {"vessel_id": vessel_id, "dataset_id": dataset_id}
            for vessel_id in [
                "785101812-2127-e5d2-e8bf-7152c5259f5f",
                "2339c52c3-3a84-1603-f968-d8890f23e1ed",
                "2d26aa452-2d4f-4cae-2ec4-377f85e88dcb",
            ]
        ],
    )
    data: VesselInsightItem = cast(VesselInsightItem, result.data())
    assert isinstance(result, VesselInsightResult)
    assert isinstance(data, VesselInsightItem)
    assert data.apparent_fishing is not None
    assert data.gap is not None
    assert data.coverage is not None
    if dataset_id not in (
        VesselDataset.VESSEL_IDENTITY_V4_0,
        VesselDataset.VESSEL_IDENTITY_V3_0,
    ):
        assert data.apparent_longline_set_events is not None
    assert data.vessel_identity is not None
    assert data.vessel_identity.iuu_vessel_list is not None
    assert data.vessel_identity.flag_changes is not None
    assert data.vessel_identity.mou_list is not None

    df: pd.DataFrame = cast(pd.DataFrame, result.df())
    assert isinstance(df, pd.DataFrame)
    assert len(df) >= 1, "Expected at least one row in the DataFrame."
    assert list(df.columns) == list(dict(data).keys())
