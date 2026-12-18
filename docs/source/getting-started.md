# Getting Started

<a href="https://colab.research.google.com/github/GlobalFishingWatch/gfw-api-python-client/blob/develop/notebooks/getting-started.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/></a>

This guide introduces you to the basics of using the [gfw-api-python-client](https://github.com/GlobalFishingWatch/gfw-api-python-client). For detailed and alternative installation instructions, please refer to the [Installation](installation) section. Here is a [Jupyter Notebook](https://github.com/GlobalFishingWatch/gfw-api-python-client/blob/develop/notebooks/getting-started.ipynb) version for this guide.

> **Note:** See the [Datasets](https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/key-concepts#api-dataset), [Data Caveats](https://globalfishingwatch.org/our-apis/documentation/docs/v3/general-api-doc/data-caveats), and [Terms of Use](https://globalfishingwatch.org/our-apis/documentation/docs/license-rate-limits#terms-of-use) pages in the [GFW API documentation](https://globalfishingwatch.org/our-apis/documentation/) for details on GFW data, API licenses, and rate limits.

## Authorization

Before using the `gfw-api-python-client`, you need to obtain an API access token from the [Global Fishing Watch API portal](https://globalfishingwatch.org/our-apis/tokens). This token is crucial for authenticating your requests. For security and convenience, it's highly recommended to set your access token as an environment variable.

### Linux/macOS

```bash
export GFW_API_ACCESS_TOKEN="<PASTE_YOUR_GFW_API_ACCESS_TOKEN_HERE>"
```

### Windows

```powershell
$env:GFW_API_ACCESS_TOKEN = "<PASTE_YOUR_GFW_API_ACCESS_TOKEN_HERE>"
```

### Google Colaboratory

1.  Click the **key icon** (🔑) in the left sidebar to open **Secrets**.
2.  Add a new secret named `GFW_API_ACCESS_TOKEN`.
3.  Paste your API access token as the **value** and enable **Notebook access**.

![Google Colaboratory Authorization](_static/google-colaboratory-authorization.png)

## Installation

The latest release of `gfw-api-python-client` is available from both the
[Python Package Index (PyPI)](https://pypi.org/project/gfw-api-python-client/)
and [Conda](https://anaconda.org/conda-forge/gfw-api-python-client).

Install the latest release from [PyPI](https://pypi.org/project/gfw-api-python-client/):

```bash
pip install gfw-api-python-client
```

Install the latest release from [Conda](https://anaconda.org/conda-forge/gfw-api-python-client):

```bash
conda install -c conda-forge gfw-api-python-client
```

For more detailed installation instructions, including setting up a virtual environment, please see the dedicated [Installation](installation) section.

## Basic Usage

<a href="https://colab.research.google.com/github/GlobalFishingWatch/gfw-api-python-client/blob/develop/notebooks/getting-started.ipynb" target="_parent"><img src="https://colab.research.google.com/assets/colab-badge.svg" alt="Open In Colab"/></a>

Once installed, you can import and use `gfw-api-python-client` in your Python codes:

```python
import datetime
import os

import gfwapiclient as gfw


access_token = os.environ.get(
    "GFW_API_ACCESS_TOKEN",
    "<OR_PASTE_YOUR_GFW_API_ACCESS_TOKEN_HERE>",
)

gfw_client = gfw.Client(
    access_token=access_token,
)
```

> **Important:** The `gfw-api-python-client` is **async-first**: all API methods are asynchronous and must be executed using Python's `async` / `await` syntax. **Environments with built-in async support** (e.g., _Jupyter Notebook_, _Google Colab_, and async web frameworks such as _FastAPI_) can call client methods directly using `await`, with no additional setup. **Environments without built-in async support** (e.g., _plain Python scripts_, _Python modules_, or synchronous web frameworks such as _Flask_ and _Django_) must explicitly run asynchronous code using an event loop. This can be done with tools such as [`asyncio.run`](https://docs.python.org/3/library/asyncio.html), [`trio.run`](https://trio.readthedocs.io/en/stable/), [`anyio.run`](https://anyio.readthedocs.io/en/stable/), or framework-specific async integration.

> **Tip:** Use [IPython](https://ipython.readthedocs.io/en/stable/) or Python 3.11+ with `python -m asyncio` to run `gfw-api-python-client` code interactively, as these environments support executing `async` / `await` expressions directly in the console.

### Running in a plain Python script

The examples in this guide are written to be read in sequence and run where `await` works directly, such as Jupyter or Google Colab. To run them from a `.py` file, put the calls inside an `async` function and start it with `asyncio.run`:

```python
import asyncio
import os

import gfwapiclient as gfw


async def main() -> None:
    gfw_client = gfw.Client(
        access_token=os.environ["GFW_API_ACCESS_TOKEN"],
    )

    vessel_search_result = await gfw_client.vessels.search_vessels(
        query="412331038",
    )

    print(vessel_search_result.vessel_ids)


if __name__ == "__main__":
    asyncio.run(main())
```

Save it as `example.py`, set `GFW_API_ACCESS_TOKEN` in your environment, then run `python example.py`. Every other example in this guide works the same way once the calls sit inside `main()`.

## Making API Requests

### Searching for a Vessel by MMSI

```python
vessel_search_result = await gfw_client.vessels.search_vessels(
    query="412331038",
)

vessel_search_ids = vessel_search_result.vessel_ids

print(vessel_search_ids)
```

**Output:**

```
['da2b09b31-127e-27e0-fe5f-d6d87e96de6a',
 '755a48dd4-4bee-4bcf-7b5f-9baea058fc7b',
 '3dad49b0b-b2e0-9347-0c4c-e39fea560f9f']
```

> **Note:** It is recommended to prioritize vessels that include both `registry_info` and `self_reported_info` (AIS), as this indicates a successful match between registry data and AIS information. See how the [Vessels API](https://globalfishingwatch.org/our-apis/documentation/docs/v3/vessels) is used in the [Vessel Viewer](https://globalfishingwatch.org/map/) [here](https://globalfishingwatch.org/our-apis/assets/2024_Vessel_Viewer_and_APIs_behind_It.pdf).

### Getting Details of Vessels Filtered by Vessel Searched IDs

```python
vessels_result = await gfw_client.vessels.get_vessels_by_ids(
    ids=vessel_search_ids,
)

vessel_ids = vessels_result.vessel_ids

print(vessel_ids)
```

**Output:**

```
['da2b09b31-127e-27e0-fe5f-d6d87e96de6a',
 '755a48dd4-4bee-4bcf-7b5f-9baea058fc7b',
 '3dad49b0b-b2e0-9347-0c4c-e39fea560f9f']
```

### Getting Insights Related to Fishing Events for the Vessel Searched

> **Important:** `start_date` must be on or after `January 1, 2020`. [Insights](https://globalfishingwatch.org/our-apis/documentation/docs/v3/insights) are available from `January 1, 2020` onwards.

```python
start_date = min(vessels_result.transmission_dates_from)
start_date = max(start_date, datetime.date.fromisoformat("2020-01-01"))

end_date = max(vessels_result.transmission_dates_to)

insights_result = await gfw_client.insights.get_vessel_insights(
    includes=["FISHING"],
    start_date=start_date,
    end_date=end_date,
    vessels=vessel_ids,
)

insights_df = insights_result.df()

print(insights_df.info())
```

**Output:**

```
<class 'pandas.DataFrame'>
RangeIndex: 1 entries, 0 to 0
Data columns (total 6 columns):
 #   Column                       Non-Null Count  Dtype
---  ------                       --------------  -----
 0   period                       1 non-null      object
 1   vessel_ids_without_identity  0 non-null      object
 2   gap                          0 non-null      object
 3   coverage                     0 non-null      object
 4   apparent_fishing             1 non-null      object
 5   vessel_identity              0 non-null      object
dtypes: object(6)
memory usage: 180.0+ bytes
```

```python
insights_data = insights_result.data()

print(dict(insights_data.apparent_fishing.period_selected_counters))
```

**Output:**

```
{'events': 263,
 'events_gap_off': None,
 'events_in_rfmo_without_known_authorization': 163,
 'events_in_no_take_mpas': 0}
```

### Getting Fishing Events for the Vessels Searched

```python
events_result = await gfw_client.events.get_all_events(
    datasets=["public-global-fishing-events:latest"],
    start_date=start_date,
    end_date=end_date,
    vessels=vessel_ids,
)

events_df = events_result.df()

print(events_df.info())
```

**Output:**

```
<class 'pandas.DataFrame'>
RangeIndex: 263 entries, 0 to 262
Data columns (total 14 columns):
 #   Column        Non-Null Count  Dtype
---  ------        --------------  -----
 0   start         263 non-null    datetime64[us, UTC]
 1   end           263 non-null    datetime64[us, UTC]
 2   id            263 non-null    str
 3   type          263 non-null    str
 4   position      263 non-null    object
 5   regions       263 non-null    object
 6   bounding_box  263 non-null    object
 7   distances     263 non-null    object
 8   vessel        263 non-null    object
 9   encounter     0 non-null      object
 10  fishing       263 non-null    object
 11  gap           0 non-null      object
 12  loitering     0 non-null      object
 13  port_visit    0 non-null      object
dtypes: datetime64[us, UTC](2), object(10), str(2)
memory usage: 28.9+ KB
```

## Next Steps

This guide has provided you with the fundamental steps to install and use the `gfw-api-python-client` for making basic API requests.

To further explore the capabilities of our APIs (`4Wings`, `Vessels`, `Events`, `Insights`, `Datasets`, `Bulk Download`, `References`, etc.), please refer to the detailed [Usage Guides](usage-guides/index) and [Workflow Guides](workflow-guides/index). These guides delve into specific use cases and demonstrate how to effectively leverage the `gfw-api-python-client` for your data exploration needs.

Happy coding and data exploring!
