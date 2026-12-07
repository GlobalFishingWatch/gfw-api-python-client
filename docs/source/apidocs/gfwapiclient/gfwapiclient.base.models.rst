:py:mod:`gfwapiclient.base.models`
==================================

.. py:module:: gfwapiclient.base.models

.. autodoc2-docstring:: gfwapiclient.base.models
   :allowtitles:

Module Contents
---------------

Classes
~~~~~~~

.. list-table::
   :class: autosummary longtable
   :align: left

   * - :py:obj:`BaseModel <gfwapiclient.base.models.BaseModel>`
     - .. autodoc2-docstring:: gfwapiclient.base.models.BaseModel
          :summary:
   * - :py:obj:`RegionDataset <gfwapiclient.base.models.RegionDataset>`
     - .. autodoc2-docstring:: gfwapiclient.base.models.RegionDataset
          :summary:
   * - :py:obj:`Region <gfwapiclient.base.models.Region>`
     - .. autodoc2-docstring:: gfwapiclient.base.models.Region
          :summary:
   * - :py:obj:`OnInvalid <gfwapiclient.base.models.OnInvalid>`
     - .. autodoc2-docstring:: gfwapiclient.base.models.OnInvalid
          :summary:
   * - :py:obj:`SupportsGeoJsonInterface <gfwapiclient.base.models.SupportsGeoJsonInterface>`
     - .. autodoc2-docstring:: gfwapiclient.base.models.SupportsGeoJsonInterface
          :summary:
   * - :py:obj:`GeoJson <gfwapiclient.base.models.GeoJson>`
     - .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson
          :summary:

Data
~~~~

.. list-table::
   :class: autosummary longtable
   :align: left

   * - :py:obj:`__all__ <gfwapiclient.base.models.__all__>`
     - .. autodoc2-docstring:: gfwapiclient.base.models.__all__
          :summary:

API
~~~

.. py:data:: __all__
   :canonical: gfwapiclient.base.models.__all__
   :value: ['BaseModel', 'GeoJson', 'Geometry', 'OnInvalid', 'Region', 'RegionDataset']

   .. autodoc2-docstring:: gfwapiclient.base.models.__all__

.. py:class:: BaseModel(/, **data: typing.Any)
   :canonical: gfwapiclient.base.models.BaseModel

   Bases: :py:obj:`pydantic.BaseModel`

   .. autodoc2-docstring:: gfwapiclient.base.models.BaseModel

   .. rubric:: Initialization

   .. autodoc2-docstring:: gfwapiclient.base.models.BaseModel.__init__

   .. py:attribute:: model_config
      :canonical: gfwapiclient.base.models.BaseModel.model_config
      :type: typing.ClassVar[pydantic.ConfigDict]
      :value: 'ConfigDict(...)'

      .. autodoc2-docstring:: gfwapiclient.base.models.BaseModel.model_config

.. py:class:: RegionDataset()
   :canonical: gfwapiclient.base.models.RegionDataset

   Bases: :py:obj:`str`, :py:obj:`enum.Enum`

   .. autodoc2-docstring:: gfwapiclient.base.models.RegionDataset

   .. rubric:: Initialization

   .. autodoc2-docstring:: gfwapiclient.base.models.RegionDataset.__init__

   .. py:attribute:: PUBLIC_EEZ_AREAS
      :canonical: gfwapiclient.base.models.RegionDataset.PUBLIC_EEZ_AREAS
      :value: 'public-eez-areas'

      .. autodoc2-docstring:: gfwapiclient.base.models.RegionDataset.PUBLIC_EEZ_AREAS

   .. py:attribute:: PUBLIC_MPA_ALL
      :canonical: gfwapiclient.base.models.RegionDataset.PUBLIC_MPA_ALL
      :value: 'public-mpa-all'

      .. autodoc2-docstring:: gfwapiclient.base.models.RegionDataset.PUBLIC_MPA_ALL

   .. py:attribute:: PUBLIC_RFMO
      :canonical: gfwapiclient.base.models.RegionDataset.PUBLIC_RFMO
      :value: 'public-rfmo'

      .. autodoc2-docstring:: gfwapiclient.base.models.RegionDataset.PUBLIC_RFMO

.. py:class:: Region(/, **data: typing.Any)
   :canonical: gfwapiclient.base.models.Region

   Bases: :py:obj:`gfwapiclient.base.models.BaseModel`

   .. autodoc2-docstring:: gfwapiclient.base.models.Region

   .. rubric:: Initialization

   .. autodoc2-docstring:: gfwapiclient.base.models.Region.__init__

   .. py:attribute:: dataset
      :canonical: gfwapiclient.base.models.Region.dataset
      :type: typing.Optional[gfwapiclient.base.models.RegionDataset]
      :value: 'Field(...)'

      .. autodoc2-docstring:: gfwapiclient.base.models.Region.dataset

   .. py:attribute:: id
      :canonical: gfwapiclient.base.models.Region.id
      :type: typing.Optional[str]
      :value: 'Field(...)'

      .. autodoc2-docstring:: gfwapiclient.base.models.Region.id

   .. py:method:: normalize_id(value: typing.Any) -> typing.Optional[typing.Any]
      :canonical: gfwapiclient.base.models.Region.normalize_id
      :classmethod:

      .. autodoc2-docstring:: gfwapiclient.base.models.Region.normalize_id

.. py:class:: OnInvalid()
   :canonical: gfwapiclient.base.models.OnInvalid

   Bases: :py:obj:`str`, :py:obj:`enum.Enum`

   .. autodoc2-docstring:: gfwapiclient.base.models.OnInvalid

   .. rubric:: Initialization

   .. autodoc2-docstring:: gfwapiclient.base.models.OnInvalid.__init__

   .. py:attribute:: RAISE
      :canonical: gfwapiclient.base.models.OnInvalid.RAISE
      :value: 'raise'

      .. autodoc2-docstring:: gfwapiclient.base.models.OnInvalid.RAISE

   .. py:attribute:: IGNORE
      :canonical: gfwapiclient.base.models.OnInvalid.IGNORE
      :value: 'ignore'

      .. autodoc2-docstring:: gfwapiclient.base.models.OnInvalid.IGNORE

.. py:class:: SupportsGeoJsonInterface
   :canonical: gfwapiclient.base.models.SupportsGeoJsonInterface

   Bases: :py:obj:`typing.Protocol`

   .. autodoc2-docstring:: gfwapiclient.base.models.SupportsGeoJsonInterface

   .. py:property:: __geo_interface__
      :canonical: gfwapiclient.base.models.SupportsGeoJsonInterface.__geo_interface__
      :type: typing.Dict[str, typing.Any]

      .. autodoc2-docstring:: gfwapiclient.base.models.SupportsGeoJsonInterface.__geo_interface__

.. py:class:: GeoJson
   :canonical: gfwapiclient.base.models.GeoJson

   Bases: :py:obj:`geojson_pydantic.features.FeatureCollection`\ [\ :py:obj:`geojson_pydantic.features.Feature`\ [\ :py:obj:`geojson_pydantic.geometries.Geometry`\ , :py:obj:`typing.Union`\ [\ :py:obj:`typing.Dict`\ [\ :py:obj:`str`\ , :py:obj:`typing.Any`\ ]\ , :py:obj:`gfwapiclient.base.models.BaseModel`\ ]\ ]\ ]

   .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson

   .. py:attribute:: _file_path_adapter
      :canonical: gfwapiclient.base.models.GeoJson._file_path_adapter
      :type: typing.ClassVar[typing.Optional[pydantic.TypeAdapter[pydantic.FilePath]]]
      :value: None

      .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson._file_path_adapter

   .. py:attribute:: _json_dict_adapter
      :canonical: gfwapiclient.base.models.GeoJson._json_dict_adapter
      :type: typing.ClassVar[typing.Optional[pydantic.TypeAdapter[pydantic.Json[typing.Dict[str, typing.Any]]]]]
      :value: None

      .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson._json_dict_adapter

   .. py:method:: to_geometry() -> geojson_pydantic.geometries.Geometry
      :canonical: gfwapiclient.base.models.GeoJson.to_geometry

      .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson.to_geometry

   .. py:method:: normalize_geojson(value: typing.Any) -> typing.Optional[typing.Any]
      :canonical: gfwapiclient.base.models.GeoJson.normalize_geojson
      :classmethod:

      .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson.normalize_geojson

   .. py:method:: from_file_or_geojson(*, source: typing.Union[str, pathlib.Path, typing.Dict[str, typing.Any], gfwapiclient.base.models.SupportsGeoJsonInterface], **kwargs: typing.Any) -> typing.Self
      :canonical: gfwapiclient.base.models.GeoJson.from_file_or_geojson
      :classmethod:

      .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson.from_file_or_geojson

   .. py:method:: parse_file_path(*, value: str, on_invalid: gfwapiclient.base.models.OnInvalid = OnInvalid.IGNORE) -> typing.Optional[pathlib.Path]
      :canonical: gfwapiclient.base.models.GeoJson.parse_file_path
      :classmethod:

      .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson.parse_file_path

   .. py:method:: parse_geojson_json(*, value: str, on_invalid: gfwapiclient.base.models.OnInvalid = OnInvalid.IGNORE) -> typing.Optional[typing.Dict[str, typing.Any]]
      :canonical: gfwapiclient.base.models.GeoJson.parse_geojson_json
      :classmethod:

      .. autodoc2-docstring:: gfwapiclient.base.models.GeoJson.parse_geojson_json
