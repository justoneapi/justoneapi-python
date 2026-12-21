from __future__ import annotations

from typing import Any

from justoneapi._resource import BaseResource
from justoneapi._response import ApiResponse


class FacebookResource(BaseResource):
    """Generated resource for Facebook."""

    def search_post_v1(
        self,
        *,
        keyword: str,
        start_date: str | None = None,
        end_date: str | None = None,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Post Search

        Searches public Facebook posts by keyword with optional inclusive date-range filters and cursor pagination. Use it to find topic-related posts or continue a time-bounded public-content search.

        Args:
            keyword: Keyword to search for in public posts. Supports basic text matching.
            start_date: Start date for the search range (inclusive), formatted as yyyy-MM-dd.
            end_date: End date for the search range (inclusive), formatted as yyyy-MM-dd.
            cursor: Pagination cursor for fetching the next set of results.
        """
        return self._get(
            "/api/facebook/search-post/v1",
            {
                "keyword": keyword,
                "startDate": start_date,
                "endDate": end_date,
                "cursor": cursor,
            },
        )

    def get_post_detail_v1(
        self,
        *,
        post_id: str,
    ) -> ApiResponse[Any]:
        """
        Get Post Detail

        Retrieves a public Facebook post by its encoded story ID. Use it to inspect the content and engagement of a known post.

        Args:
            post_id: The encoded Facebook story ID, such as the id on a post node returned by a Facebook feed.
        """
        return self._get(
            "/api/facebook/get-post-detail/v1",
            {
                "postId": post_id,
            },
        )

    def get_profile_id_v1(
        self,
        *,
        url: str,
    ) -> ApiResponse[Any]:
        """
        Get Profile ID

        Resolves the Facebook profile ID associated with a submitted profile-path value. Use it to obtain the identifier required before retrieving posts for a known public profile.

        Args:
            url: The path portion of the Facebook profile URL, such as /<profile-path>. Do not include the scheme or host.
        """
        return self._get(
            "/api/facebook/get-profile-id/v1",
            {
                "url": url,
            },
        )

    def search_pages_v1(
        self,
        *,
        keyword: str,
        cursor: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Search Pages

        Searches Facebook Pages by keyword with cursor pagination. Use it to discover brand, organization, or creator Pages.

        Args:
            keyword: The search term for finding Facebook Pages.
            cursor: The end_cursor from the previous response at data.data.search_query.combined_results.page_info. Omit for the first page.
        """
        return self._get(
            "/api/facebook/search-pages/v1",
            {
                "keyword": keyword,
                "cursor": cursor,
            },
        )

    def get_page_detail_v1(
        self,
        *,
        page_id: str,
    ) -> ApiResponse[Any]:
        """
        Get Page Detail

        Retrieves the public profile details of a Facebook Page by ID. Use it to identify and enrich a known brand, organization, or creator Page.

        Args:
            page_id: The Facebook Page ID.
        """
        return self._get(
            "/api/facebook/get-page-detail/v1",
            {
                "pageId": page_id,
            },
        )

    def get_profile_posts_v1(
        self,
        *,
        profile_id: str,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Get Profile Posts

        Retrieves public posts for a Facebook profile ID with cursor pagination. Use it to browse a known profile's public posting history or continue through subsequent post pages.

        Args:
            profile_id: The unique Facebook profile ID.
            cursor: Pagination cursor for fetching the next set of results.
        """
        return self._get(
            "/api/facebook/get-profile-posts/v1",
            {
                "profileId": profile_id,
                "cursor": cursor,
            },
        )

    def get_profile_posts_v2(
        self,
        *,
        profile_id: str,
        cursor: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Get Profile Posts

        Retrieves public Reels for a Facebook Page ID with cursor pagination. Use it to browse a Page's short videos or continue through subsequent pages of Reels.

        Args:
            profile_id: The Facebook Page ID.
            cursor: The end_cursor from the previous response at data.data.user.created_all_videos.page_info. Omit for the first page.
        """
        return self._get(
            "/api/facebook/get-profile-posts/v2",
            {
                "profileId": profile_id,
                "cursor": cursor,
            },
        )

    def get_page_feed_v1(
        self,
        *,
        page_id: str,
        cursor: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Get Page Feed

        Retrieves posts from a Facebook Page by ID with cursor pagination. Use it to follow published content on a known brand or creator Page.

        Args:
            page_id: The Facebook Page ID.
            cursor: The end_cursor from the previous response at data.data.node.timeline_feed_units.page_info. Omit for the first page.
        """
        return self._get(
            "/api/facebook/get-page-feed/v1",
            {
                "pageId": page_id,
                "cursor": cursor,
            },
        )

    def get_profile_reels_v1(
        self,
        *,
        profile_id: str,
        cursor: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Get Profile Reels

        Retrieves public Reels from a personal Facebook profile by profile ID with cursor pagination. Use it to browse short videos from a known creator profile.

        Args:
            profile_id: The ID of the personal Facebook profile.
            cursor: The end_cursor from the previous response at data.data.user.created_all_videos.page_info. Omit for the first page.
        """
        return self._get(
            "/api/facebook/get-profile-reels/v1",
            {
                "profileId": profile_id,
                "cursor": cursor,
            },
        )

    def get_reel_detail_v1(
        self,
        *,
        reel_id: str,
    ) -> ApiResponse[Any]:
        """
        Get Reel Detail

        Retrieves details for a public Facebook Reel by Reel ID. Use it to inspect a known Reel's video information and engagement.

        Args:
            reel_id: The Facebook Reel ID.
        """
        return self._get(
            "/api/facebook/get-reel-detail/v1",
            {
                "reelId": reel_id,
            },
        )

    def get_profile_videos_v1(
        self,
        *,
        profile_id: str,
        cursor: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Get Profile Videos

        Retrieves uploaded videos from a Facebook profile by ID with cursor pagination. Use it to browse a creator's video history.

        Args:
            profile_id: The Facebook profile ID.
            cursor: The end_cursor from the previous response at data.data.node.uploaded_videos.page_info. Omit for the first page.
        """
        return self._get(
            "/api/facebook/get-profile-videos/v1",
            {
                "profileId": profile_id,
                "cursor": cursor,
            },
        )

    def get_post_comments_v1(
        self,
        *,
        post_id: str,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Post Comments

        Retrieves comments for a Facebook post ID with cursor pagination. Use it to review discussion associated with a known public post or continue through subsequent comment pages.

        Args:
            post_id: The unique identifier of the Facebook post.
            cursor: Pagination cursor for fetching the next set of comments.
        """
        return self._get(
            "/api/facebook/get-post-comments/v1",
            {
                "postId": post_id,
                "cursor": cursor,
            },
        )

    def get_comment_replies_v1(
        self,
        *,
        post_id: str,
        comment_id: str,
        expansion_token: str,
    ) -> ApiResponse[Any]:
        """
        Comment Replies

        Retrieves replies to a specific Facebook post comment using the legacy post ID, comment ID, and expansion token. Use it to inspect a known comment's nested discussion.

        Args:
            post_id: The legacy numeric identifier of the Facebook post.
            comment_id: The parent comment’s legacy_comment_id from Post Comments.
            expansion_token: Pass the latest expansion_token from the same parent comment in Post Comments unchanged. Fetch the comment again if you have an older token.
        """
        return self._get(
            "/api/facebook/get-comment-replies/v1",
            {
                "postId": post_id,
                "commentId": comment_id,
                "expansionToken": expansion_token,
            },
        )

    def search_groups_v1(
        self,
        *,
        keyword: str,
        cursor: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Search Groups

        Searches Facebook groups by keyword with cursor pagination. Use it to discover groups for community research and social listening.

        Args:
            keyword: The search term for finding Facebook groups.
            cursor: The end_cursor from the previous response at data.data.search_query.combined_results.page_info. Omit for the first page.
        """
        return self._get(
            "/api/facebook/search-groups/v1",
            {
                "keyword": keyword,
                "cursor": cursor,
            },
        )

    def get_group_detail_v1(
        self,
        *,
        group_id: str,
    ) -> ApiResponse[Any]:
        """
        Get Group Detail

        Retrieves public profile information for a Facebook group by ID. Use it to check a group's name, category, and visibility before monitoring its discussions.

        Args:
            group_id: The Facebook group ID returned by group search.
        """
        return self._get(
            "/api/facebook/get-group-detail/v1",
            {
                "groupId": group_id,
            },
        )

    def get_group_feed_v1(
        self,
        *,
        group_id: str,
        order: str | None = "TOP_POSTS",
        cursor: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Get Group Feed

        Retrieves posts from a Facebook group by ID with post ordering and cursor pagination. Use it to follow discussions in a known public group.

        Args:
            group_id: The Facebook group ID returned by group search.
            order: The order of posts in the group feed. Keep the same order when paginating.  Available Values: - `RECENT_ACTIVITY`: Posts with recent activity first. - `CHRONOLOGICAL`: Posts ordered by publication time. - `TOP_POSTS`: Top posts first.
            cursor: The end_cursor from the previous response at data.data.group_address.group_feed.page_info. Omit for the first page.
        """
        return self._get(
            "/api/facebook/get-group-feed/v1",
            {
                "groupId": group_id,
                "order": order,
                "cursor": cursor,
            },
        )
