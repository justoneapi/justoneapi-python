from __future__ import annotations

from typing import Any

from justoneapi._resource import BaseResource
from justoneapi._response import ApiResponse


class BaiduTiebaResource(BaseResource):
    """Generated resource for Baidu Tieba."""

    def hot_list_v1(
        self,
    ) -> ApiResponse[Any]:
        """
        Hot List

        Retrieves topics ranked on Baidu Tieba's public Hot Discussion List, including displayed discussion popularity and original topic links. Use it to track trending forum discussions.
        """
        return self._get(
            "/api/baidu-tieba/hot-list/v1",
            {},
        )
