from __future__ import annotations

from typing import Any

from justoneapi._resource import BaseResource
from justoneapi._response import ApiResponse


class BaiduIndexResource(BaseResource):
    """Generated resource for Baidu Index."""

    def get_keyword_index_v1(
        self,
        *,
        keyword: str,
        date: str,
        region_scope: str,
        device: str,
        region_name: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Daily Keyword Search Index

        Retrieves the Baidu Search Index for one keyword, calendar day, region, and device scope. Use separate requests to compare keywords, places, or dates.

        Args:
            keyword: One keyword of up to 20 characters.
            date: One past calendar date in China time (UTC+8), in YYYY-MM-DD format.
            region_scope: One geographic scope.
            device: One device scope. ALL selects the combined PC and mobile index.
            region_name: The Chinese name of one province or city. Required for PROVINCE or CITY. Omit for NATIONAL.
        """
        return self._get(
            "/api/baidu-index/get-keyword-index/v1",
            {
                "keyword": keyword,
                "date": date,
                "regionScope": region_scope,
                "device": device,
                "regionName": region_name,
            },
        )
