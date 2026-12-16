from __future__ import annotations

from typing import Any

from justoneapi._resource import BaseResource
from justoneapi._response import ApiResponse


class TaobaoResource(BaseResource):
    """Generated resource for Taobao and Tmall."""

    def get_item_detail_v1(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID through the V1 endpoint. Use it to perform direct product lookup for catalog research, product monitoring, or ecommerce analysis.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v1",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v2(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID, including product attributes, main images and video, shop information, shipping information, and SKU prices and stock. Use it for product sourcing, catalog research, and inventory monitoring.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v2",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v3(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID through the V3 endpoint. Use it to perform direct product lookup for catalog research, product monitoring, or ecommerce analysis.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v3",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v4(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID through the V4 endpoint. Use it to perform direct product lookup for catalog research, product monitoring, or ecommerce analysis.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v4",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v5(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID through the V5 endpoint. Use it to perform direct product lookup for catalog research, product monitoring, or ecommerce analysis.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v5",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v6(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID through the V6 endpoint, including approximate sales, shipping fees and free-shipping status. Use it for product research and ecommerce monitoring.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v6",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v7(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID through the V7 endpoint. Use it to perform direct product lookup for catalog research, product monitoring, or ecommerce analysis.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v7",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v8(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID through the V8 endpoint, which provides accurate SKU quantity information. Use it to perform direct product lookup for catalog research, product monitoring, or ecommerce analysis.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v8",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v9(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao or Tmall product details by item ID through the V9 endpoint. Use it to perform direct product lookup for catalog research, product monitoring, or ecommerce analysis.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-detail/v9",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v11(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao product details by item ID. Use it to look up product information for catalog research or monitoring.

        Args:
            item_id: Taobao product ID.
        """
        return self._get(
            "/api/taobao/get-item-detail/v11",
            {
                "itemId": item_id,
            },
        )

    def get_item_detail_v12(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Details

        Retrieves Taobao product details by item ID. Use it to look up product information for catalog research or monitoring.

        Args:
            item_id: Taobao product ID.
        """
        return self._get(
            "/api/taobao/get-item-detail/v12",
            {
                "itemId": item_id,
            },
        )

    def get_item_description_v1(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Description Images

        Retrieves Taobao or Tmall product description HTML and a separate list of description images by item ID. Use it to collect listing description assets for catalog preparation and product content review.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
        """
        return self._get(
            "/api/taobao/get-item-description/v1",
            {
                "itemId": item_id,
            },
        )

    def get_item_comment_v3(
        self,
        *,
        item_id: str,
        order_type: str | None = "feedbackdate",
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Product Reviews

        Retrieves Taobao and Tmall product reviews by item ID with page-based pagination and configurable sorting. Use it to analyze customer feedback.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
            order_type: Sort order for the result set.  Available Values: - `feedbackdate`: Sort by feedback date - `general`: General sorting
            page: Page number for pagination.
        """
        return self._get(
            "/api/taobao/get-item-comment/v3",
            {
                "itemId": item_id,
                "orderType": order_type,
                "page": page,
            },
        )

    def get_social_feed_v1(
        self,
        *,
        item_id: str,
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Product Questions

        Retrieves the Taobao or Tmall product social feed by item ID with page-based pagination. Use it to review product questions and related discussion during customer-concern or product research.

        Args:
            item_id: Unique product identifier on Taobao/Tmall (item ID).
            page: Page number for pagination.
        """
        return self._get(
            "/api/taobao/get-social-feed/v1",
            {
                "itemId": item_id,
                "page": page,
            },
        )

    def get_shop_item_list_v1(
        self,
        *,
        user_id: str,
        sort: str | None = "_sale",
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Shop Product List

        Retrieves products from a Taobao or Tmall shop by seller or user ID, with page-based pagination and default or sales sorting. Use it to browse or monitor a seller catalog.

        Args:
            user_id: Shop identifier. Also known as Seller ID or User ID (they refer to the same value).
            sort: Sort order for the result set.  Available Values: - `_sale`: Sales - `_default`: Default
            page: Page number for pagination.
        """
        return self._get(
            "/api/taobao/get-shop-item-list/v1",
            {
                "userId": user_id,
                "sort": sort,
                "page": page,
            },
        )

    def get_shop_item_list_v2(
        self,
        *,
        user_id: str,
        shop_id: str,
        sort: str | None = "sales-des",
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Shop Product List

        Retrieves products from a Taobao or Tmall shop using both seller or user ID and shop ID, with page-based pagination and sorting by sales, new arrivals, credit, or price. Use it to browse a known shop catalog.

        Args:
            user_id: Shop identifier. Also known as Seller ID or User ID (they refer to the same value).
            shop_id: Unique shop identifier on Taobao/Tmall (shop ID).
            sort: Sort order for the result set.  Available Values: - `sales-des`: Sales, highest first - `new-des`: New arrivals, newest first - `credit-des`: Credit, highest first - `price-asc`: Price, lowest first - `price-des`: Price, highest first
            page: Page number for pagination.
        """
        return self._get(
            "/api/taobao/get-shop-item-list/v2",
            {
                "userId": user_id,
                "shopId": shop_id,
                "sort": sort,
                "page": page,
            },
        )

    def get_shop_item_list_v3(
        self,
        *,
        user_id: str,
        shop_id: str,
        sort: str | None = "new",
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Shop Product List

        Retrieves products from a Taobao or Tmall shop by seller ID and shop ID with page-based pagination and configurable sorting, including a new-arrivals sort for discovering a shop's latest products. Use it to browse or monitor a known seller's catalog.

        Args:
            user_id: Shop identifier. Also known as Seller ID or User ID (they refer to the same value).
            shop_id: Unique shop identifier on Taobao/Tmall (shop ID).
            sort: Sort order for the result set.  Available Values: - `comprehensive`: Comprehensive sorting - `sales`: Sort by sales volume - `new`: Sort by new arrivals, newest first - `favorites`: Sort by favorites
            page: Page number for pagination.
        """
        return self._get(
            "/api/taobao/get-shop-item-list/v3",
            {
                "userId": user_id,
                "shopId": shop_id,
                "sort": sort,
                "page": page,
            },
        )

    def get_shop_item_list_v4(
        self,
        *,
        seller_id: str,
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Shop Product List

        Retrieves products from a Taobao or Tmall shop by seller ID with page-based pagination. Use it to browse or monitor a known seller's catalog across result pages.

        Args:
            seller_id: Taobao/Tmall seller user ID used to identify the shop.
            page: Page number for pagination.
        """
        return self._get(
            "/api/taobao/get-shop-item-list/v4",
            {
                "sellerId": seller_id,
                "page": page,
            },
        )

    def get_shop_item_list_v5(
        self,
        *,
        seller_id: str,
        shop_id: str,
        cat_id: str | None = None,
        keyword: str | None = None,
        sort: str | None = "comprehensive",
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Shop Product List

        Retrieves products from a Taobao shop by seller ID and shop ID, with optional shop-category filtering, keyword search, sorting, and page-based pagination. Use it to browse a shop catalog or find matching products within a shop.

        Args:
            seller_id: Taobao seller user ID associated with the shop.
            shop_id: Taobao shop ID associated with the seller.
            cat_id: Shop category ID from Shop Detail. Omit to include all shop categories.
            keyword: Keyword to search for products within the shop. Omit to list products without a keyword filter.
            sort: Product sort order.  Available Values: - `comprehensive`: Comprehensive sorting - `sales`: Sort by sales volume - `new`: Sort by new arrivals, newest first - `price-asc`: Price, lowest first - `price-desc`: Price, highest first
            page: Page number, starting from 1.
        """
        return self._get(
            "/api/taobao/get-shop-item-list/v5",
            {
                "sellerId": seller_id,
                "shopId": shop_id,
                "catId": cat_id,
                "keyword": keyword,
                "sort": sort,
                "page": page,
            },
        )

    def get_shop_item_list_v6(
        self,
        *,
        seller_id: str,
        shop_id: str,
        sort: str | None = "sales",
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Shop Product List

        Lists products in a Taobao shop by seller ID and shop ID, with pagination and sorting by sales, new arrivals, favorites, or overall ranking. Use it to compare monthly sales across products or track new arrivals.

        Args:
            seller_id: Taobao seller user ID associated with the shop.
            shop_id: Taobao shop ID associated with the seller.
            sort: Product sort order.  Available Values: - `comprehensive`: Comprehensive sorting - `sales`: Sort by sales volume - `new`: Sort by new arrivals, newest first - `favorites`: Sort by favorites
            page: Page number, starting from 1.
        """
        return self._get(
            "/api/taobao/get-shop-item-list/v6",
            {
                "sellerId": seller_id,
                "shopId": shop_id,
                "sort": sort,
                "page": page,
            },
        )

    def get_shop_detail_v1(
        self,
        *,
        seller_id: str,
        shop_id: str,
    ) -> ApiResponse[Any]:
        """
        Shop Detail

        Retrieves a Taobao shop's homepage information, shop categories, and default product listing by seller ID and shop ID. Use it to inspect a shop and discover its categories before querying products.

        Args:
            seller_id: Taobao seller user ID associated with the shop.
            shop_id: Taobao shop ID associated with the seller.
        """
        return self._get(
            "/api/taobao/get-shop-detail/v1",
            {
                "sellerId": seller_id,
                "shopId": shop_id,
            },
        )

    def get_item_sale_v1(
        self,
        *,
        item_id: str,
    ) -> ApiResponse[Any]:
        """
        Product Sales

        Retrieves the monthly sales count for a Taobao product by item ID. Use it to monitor or compare recent product sales.

        Args:
            item_id: Taobao product ID.
        """
        return self._get(
            "/api/taobao/get-item-sale/v1",
            {
                "itemId": item_id,
            },
        )

    def search_item_list_v1(
        self,
        *,
        keyword: str,
        sort: str | None = "_sale",
        tmall: bool | None = False,
        start_price: str | None = None,
        end_price: str | None = None,
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Product Search

        Searches Taobao and Tmall products by keyword with page, sort, optional Tmall-only, and inclusive price-range filters. Use it to discover products and narrow ecommerce research.

        Args:
            keyword: Search keyword.
            sort: Sort order for the result set.  Available Values: - `_sale`: Sales - `_bid`: Price: High to Low - `bid`: Price: Low to High - `_coefp`: General
            tmall: Whether to filter results to Tmall only.
            start_price: Minimum price filter (inclusive).
            end_price: Maximum price filter (inclusive).
            page: Page number for pagination.
        """
        return self._get(
            "/api/taobao/search-item-list/v1",
            {
                "keyword": keyword,
                "sort": sort,
                "tmall": tmall,
                "startPrice": start_price,
                "endPrice": end_price,
                "page": page,
            },
        )

    def search_item_list_v2(
        self,
        *,
        keyword: str,
        page: int | None = 1,
    ) -> ApiResponse[Any]:
        """
        Product Search

        Searches Taobao and Tmall products by keyword with page-based pagination and returns results sorted by sales. Use it to discover popular products for ecommerce research, catalog analysis, or product selection.

        Args:
            keyword: Search keyword.
            page: Page number for pagination, starting from 1.
        """
        return self._get(
            "/api/taobao/search-item-list/v2",
            {
                "keyword": keyword,
                "page": page,
            },
        )
