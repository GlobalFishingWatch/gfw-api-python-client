:py:mod:`gfwapiclient.resources.references.resources`
=====================================================

.. py:module:: gfwapiclient.resources.references.resources

.. autodoc2-docstring:: gfwapiclient.resources.references.resources
   :allowtitles:

Module Contents
---------------

Classes
~~~~~~~

.. list-table::
   :class: autosummary longtable
   :align: left

   * - :py:obj:`ReferenceResource <gfwapiclient.resources.references.resources.ReferenceResource>`
     - .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource
          :summary:

Data
~~~~

.. list-table::
   :class: autosummary longtable
   :align: left

   * - :py:obj:`__all__ <gfwapiclient.resources.references.resources.__all__>`
     - .. autodoc2-docstring:: gfwapiclient.resources.references.resources.__all__
          :summary:

API
~~~

.. py:data:: __all__
   :canonical: gfwapiclient.resources.references.resources.__all__
   :value: ['ReferenceResource']

   .. autodoc2-docstring:: gfwapiclient.resources.references.resources.__all__

.. py:class:: ReferenceResource(*, http_client: gfwapiclient.http.client.HTTPClient)
   :canonical: gfwapiclient.resources.references.resources.ReferenceResource

   Bases: :py:obj:`gfwapiclient.http.resources.BaseResource`

   .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource

   .. rubric:: Initialization

   .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource.__init__

   .. py:method:: get_eez_regions(*, id: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, label: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, iso3: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, iso_sov_1: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, iso_sov_2: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, iso_sov_3: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, territory_1: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, predicate: typing.Optional[typing.Callable[[gfwapiclient.resources.references.regions.models.response.EEZRegionItem], bool]] = None, **kwargs: typing.Any) -> gfwapiclient.resources.references.regions.models.response.EEZRegionResult
      :canonical: gfwapiclient.resources.references.resources.ReferenceResource.get_eez_regions
      :async:

      .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource.get_eez_regions

   .. py:method:: get_mpa_regions(*, id: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, label: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, predicate: typing.Optional[typing.Callable[[gfwapiclient.resources.references.regions.models.response.MPARegionItem], bool]] = None, **kwargs: typing.Any) -> gfwapiclient.resources.references.regions.models.response.MPARegionResult
      :canonical: gfwapiclient.resources.references.resources.ReferenceResource.get_mpa_regions
      :async:

      .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource.get_mpa_regions

   .. py:method:: get_rfmo_regions(*, id: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, label: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None, predicate: typing.Optional[typing.Callable[[gfwapiclient.resources.references.regions.models.response.RFMORegionItem], bool]] = None, **kwargs: typing.Any) -> gfwapiclient.resources.references.regions.models.response.RFMORegionResult
      :canonical: gfwapiclient.resources.references.resources.ReferenceResource.get_rfmo_regions
      :async:

      .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource.get_rfmo_regions

   .. py:method:: _build_field_filters_predicate(*, item_filters: typing.Dict[str, typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]]) -> typing.Callable[[typing.Union[gfwapiclient.resources.references.regions.models.response.EEZRegionItem, gfwapiclient.resources.references.regions.models.response.MPARegionItem, gfwapiclient.resources.references.regions.models.response.RFMORegionItem]], bool]
      :canonical: gfwapiclient.resources.references.resources.ReferenceResource._build_field_filters_predicate

      .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource._build_field_filters_predicate

   .. py:method:: _match_field_filters(*, field_value: typing.Optional[str] = None, field_filters: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None) -> bool
      :canonical: gfwapiclient.resources.references.resources.ReferenceResource._match_field_filters

      .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource._match_field_filters

   .. py:method:: _normalize_field_filter(*, field_filter: typing.Optional[typing.Union[str, typing.Pattern[str], typing.List[str], typing.List[typing.Pattern[str]]]] = None) -> typing.List[typing.Pattern[str]]
      :canonical: gfwapiclient.resources.references.resources.ReferenceResource._normalize_field_filter

      .. autodoc2-docstring:: gfwapiclient.resources.references.resources.ReferenceResource._normalize_field_filter
