from __future__ import annotations

from typing import Any

from justoneapi._resource import BaseResource
from justoneapi._response import ApiResponse


class TwitterResource(BaseResource):
    """Generated resource for Twitter."""

    def search_v1(
        self,
        *,
        keyword: str,
        search_type: str | None = "Top",
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Search Timeline

        Searches X (Twitter) by keyword across top, latest, media, people, or list result modes with cursor pagination. Use it to find public conversations, accounts, media, or lists related to a topic.

        Args:
            keyword: Search keyword.
            search_type: Search result type.  Available Values: - `TOP`: Top search results - `LATEST`: Latest search results - `MEDIA`: Media search results - `PEOPLE`: People search results - `LISTS`: List search results
            cursor: Pagination cursor returned by the previous response.
        """
        return self._get(
            "/api/twitter/search/v1",
            {
                "keyword": keyword,
                "searchType": search_type,
                "cursor": cursor,
            },
        )

    def search_v2(
        self,
        *,
        keyword: str,
        search_type: str | None = "TOP",
        limit: str | None = None,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Search Timeline

        Searches X (Twitter) by keyword and result type with cursor pagination. Use it to find relevant posts, accounts, photos, or videos.

        Args:
            keyword: Search keyword.
            search_type: Search result type.  Available Values: - `TOP`: Top search results - `LATEST`: Latest posts - `PEOPLE`: Matching accounts - `PHOTOS`: Posts with photos - `VIDEOS`: Posts with videos
            limit: Requested number of search results. The actual number can vary.
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/search/v2",
            {
                "keyword": keyword,
                "searchType": search_type,
                "limit": limit,
                "cursor": cursor,
            },
        )

    def search_v3(
        self,
        *,
        keyword: str,
        search_type: str | None = "Top",
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Search Timeline

        Searches public X (Twitter) posts by keyword, with Top or Latest ordering and cursor pagination. Use it to track recent posts about a topic or find its top results.

        Args:
            keyword: Search keyword.
            search_type: Sort order for matching posts.  Available Values: - `Top`: Top posts for the keyword - `Latest`: Most recent posts for the keyword
            cursor: Cursor returned in next_cursor by a previous search with the same keyword and sort order.
        """
        return self._get(
            "/api/twitter/search/v3",
            {
                "keyword": keyword,
                "searchType": search_type,
                "cursor": cursor,
            },
        )

    def get_user_detail_v1(
        self,
        *,
        rest_id: str,
    ) -> ApiResponse[Any]:
        """
        User Profile

        Retrieves an X (Twitter) user profile identified by its numeric Rest ID. Use it to review a known account before monitoring its posts or conducting creator and account research.

        Args:
            rest_id: The unique numeric identifier (Rest ID) for the X user.
        """
        return self._get(
            "/api/twitter/get-user-detail/v1",
            {
                "restId": rest_id,
            },
        )

    def get_user_posts_v1(
        self,
        *,
        rest_id: str,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        User Published Posts

        Retrieves posts published by an X (Twitter) user identified by Rest ID, with cursor pagination. Use it to browse a known account's timeline or continue through its public post history.

        Args:
            rest_id: The unique numeric identifier (Rest ID) for the X user.
            cursor: Pagination cursor for navigating through long timelines.
        """
        return self._get(
            "/api/twitter/get-user-posts/v1",
            {
                "restId": rest_id,
                "cursor": cursor,
            },
        )

    def get_post_comments_v1(
        self,
        *,
        tweet_id: str,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Post Comments

        Retrieves the latest comments for an X (Twitter) post identified by tweet ID, with cursor pagination. Use it to review recent discussion on a known post and continue through additional comment pages.

        Args:
            tweet_id: The unique identifier of the X (Twitter) post.
            cursor: Pagination cursor returned by the previous response.
        """
        return self._get(
            "/api/twitter/get-post-comments/v1",
            {
                "tweetId": tweet_id,
                "cursor": cursor,
            },
        )

    def get_post_detail_v1(
        self,
        *,
        tweet_id: str,
    ) -> ApiResponse[Any]:
        """
        Post Detail

        Retrieves the full detail of an X (Twitter) post identified by its tweet ID. Use it to inspect a known post after finding it through search, a user timeline, or an existing post URL.

        Args:
            tweet_id: The unique identifier of the X (Twitter) post.
        """
        return self._get(
            "/api/twitter/get-post-detail/v1",
            {
                "tweetId": tweet_id,
            },
        )

    def get_trends_v1(
        self,
        *,
        country: str | None = "UnitedStates",
    ) -> ApiResponse[Any]:
        """
        Trending Topics

        Retrieves current X (Twitter) trending topics for a country, defaulting to the United States. Use it to discover popular topics in a market.

        Args:
            country: Country whose trending topics to retrieve.  Available Values: - `UnitedStates`: UnitedStates - `China`: China - `India`: India - `Japan`: Japan - `Russia`: Russia - `Germany`: Germany - `Indonesia`: Indonesia - `Brazil`: Brazil - `France`: France - `UnitedKingdom`: UnitedKingdom - `Turkey`: Turkey - `Italy`: Italy - `Mexico`: Mexico - `SouthKorea`: SouthKorea - `Canada`: Canada - `Spain`: Spain - `SaudiArabia`: SaudiArabia - `Egypt`: Egypt - `Australia`: Australia - `Poland`: Poland - `Iran`: Iran - `Pakistan`: Pakistan - `Vietnam`: Vietnam - `Nigeria`: Nigeria - `Bangladesh`: Bangladesh - `Netherlands`: Netherlands - `Argentina`: Argentina - `Philippines`: Philippines - `Malaysia`: Malaysia - `Colombia`: Colombia - `UniteArabEmirates`: United Arab Emirates - `Romania`: Romania - `Belgium`: Belgium - `Switzerland`: Switzerland - `Singapore`: Singapore - `Sweden`: Sweden - `Norway`: Norway - `Austria`: Austria - `Kazakhstan`: Kazakhstan - `Algeria`: Algeria - `Chile`: Chile - `Czechia`: Czechia - `Peru`: Peru - `Iraq`: Iraq - `Israel`: Israel - `Ukraine`: Ukraine - `Denmark`: Denmark - `Portugal`: Portugal - `Hungary`: Hungary - `Greece`: Greece - `Finland`: Finland - `NewZealand`: NewZealand - `Belarus`: Belarus - `Slovakia`: Slovakia - `Serbia`: Serbia - `Lithuania`: Lithuania - `Luxembourg`: Luxembourg - `Estonia`: Estonia
        """
        return self._get(
            "/api/twitter/get-trends/v1",
            {
                "country": country,
            },
        )

    def get_trends_v2(
        self,
        *,
        woeid: str | None = None,
    ) -> ApiResponse[Any]:
        """
        Trending Topics

        Retrieves current X (Twitter) trending topics for a location identified by its WOEID. Use it to discover topics people are discussing worldwide or in a specific market.

        Args:
            woeid: Where On Earth ID for the location (1 for worldwide, 23424977 for the United States).
        """
        return self._get(
            "/api/twitter/get-trends/v2",
            {
                "woeid": woeid,
            },
        )

    def get_trend_locations_v1(
        self,
    ) -> ApiResponse[Any]:
        """
        Trend Locations

        Lists locations that support X (Twitter) trending topics, with their names and WOEIDs. Use the WOEID to request the trending topics for a selected location.
        """
        return self._get(
            "/api/twitter/get-trend-locations/v1",
            {},
        )

    def get_user_followers_v1(
        self,
        *,
        rest_id: str,
        limit: str | None = None,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        User Followers

        Lists accounts that follow an X (Twitter) account using its numeric Rest ID and cursor pagination. Use it to analyze the account's audience.

        Args:
            rest_id: Numeric Rest ID of the X account.
            limit: Requested number of accounts. The actual number can vary.
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/get-user-followers/v1",
            {
                "restId": rest_id,
                "limit": limit,
                "cursor": cursor,
            },
        )

    def get_user_following_v1(
        self,
        *,
        rest_id: str,
        limit: str | None = None,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        User Following

        Lists accounts followed by an X (Twitter) account using its numeric Rest ID and cursor pagination. Use it to explore the account's connections.

        Args:
            rest_id: Numeric Rest ID of the X account.
            limit: Requested number of accounts. The actual number can vary.
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/get-user-following/v1",
            {
                "restId": rest_id,
                "limit": limit,
                "cursor": cursor,
            },
        )

    def get_user_about_v1(
        self,
        *,
        username: str,
    ) -> ApiResponse[Any]:
        """
        User About

        Retrieves the public About this account information for an X (Twitter) username. Use it to look up an account ID and review available account context.

        Args:
            username: X username, with an optional leading @.
        """
        return self._get(
            "/api/twitter/get-user-about/v1",
            {
                "username": username,
            },
        )

    def get_user_posts_and_replies_v1(
        self,
        *,
        rest_id: str,
        limit: str | None = None,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        User Posts and Replies

        Lists posts and replies shared by an X (Twitter) account with cursor pagination. Use it to follow the account's public activity and conversations.

        Args:
            rest_id: Numeric Rest ID of the X account.
            limit: Requested number of entries. The actual number can vary.
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/get-user-posts-and-replies/v1",
            {
                "restId": rest_id,
                "limit": limit,
                "cursor": cursor,
            },
        )

    def get_user_media_v1(
        self,
        *,
        rest_id: str,
        limit: str | None = None,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        User Media

        Lists posts on the media timeline of an X (Twitter) account with cursor pagination. Use it to find the account's photos and videos.

        Args:
            rest_id: Numeric Rest ID of the X account.
            limit: Requested number of entries. The actual number can vary.
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/get-user-media/v1",
            {
                "restId": rest_id,
                "limit": limit,
                "cursor": cursor,
            },
        )

    def get_post_reposters_v1(
        self,
        *,
        tweet_id: str,
        limit: str | None = None,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Post Reposters

        Lists accounts that reposted an X (Twitter) post with cursor pagination. Use it to see who helped distribute the post.

        Args:
            tweet_id: Numeric ID of the X post.
            limit: Requested number of entries. The actual number can vary.
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/get-post-reposters/v1",
            {
                "tweetId": tweet_id,
                "limit": limit,
                "cursor": cursor,
            },
        )

    def get_post_conversation_v1(
        self,
        *,
        tweet_id: str,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Post Conversation

        Retrieves the conversation timeline around an X (Twitter) post with cursor pagination. Use it to read the post in the context of the surrounding replies.

        Args:
            tweet_id: Numeric ID of the X post.
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/get-post-conversation/v1",
            {
                "tweetId": tweet_id,
                "cursor": cursor,
            },
        )

    def get_community_detail_v1(
        self,
        *,
        community_id: str,
    ) -> ApiResponse[Any]:
        """
        Community Detail

        Retrieves information about a public X (Twitter) community, including its name, description, rules, and member count. Use it to identify the community before browsing its posts or members.

        Args:
            community_id: Numeric ID of the public X community.
        """
        return self._get(
            "/api/twitter/get-community-detail/v1",
            {
                "communityId": community_id,
            },
        )

    def get_community_posts_v1(
        self,
        *,
        community_id: str,
        limit: str | None = None,
        section: str | None = "RELEVANCE",
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Community Posts

        Lists posts from a public X (Twitter) community with relevance or recency sorting and cursor pagination. Use it to monitor conversations within the community.

        Args:
            community_id: Numeric ID of the public X community.
            limit: Requested number of entries. The actual number can vary.
            section: Sort order for community posts.  Available Values: - `RELEVANCE`: Rank posts by relevance - `RECENCY`: Rank posts by recency
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/get-community-posts/v1",
            {
                "communityId": community_id,
                "limit": limit,
                "section": section,
                "cursor": cursor,
            },
        )

    def get_community_members_v1(
        self,
        *,
        community_id: str,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        Community Members

        Lists accounts in a public X (Twitter) community with cursor pagination. Use it to see who participates in the community.

        Args:
            community_id: Numeric ID of the public X community.
            cursor: Next-page cursor returned in the previous response.
        """
        return self._get(
            "/api/twitter/get-community-members/v1",
            {
                "communityId": community_id,
                "cursor": cursor,
            },
        )

    def get_list_detail_v1(
        self,
        *,
        list_id: str,
    ) -> ApiResponse[Any]:
        """
        List Detail

        Retrieves the details of a public X (Twitter) List, including its name, description, and member and subscriber counts. Use it to identify a curated List before reading its posts.

        Args:
            list_id: Numeric ID of the public X List.
        """
        return self._get(
            "/api/twitter/get-list-detail/v1",
            {
                "listId": list_id,
            },
        )

    def get_list_posts_v1(
        self,
        *,
        list_id: str,
        limit: str | None = None,
        cursor: str | None = "",
    ) -> ApiResponse[Any]:
        """
        List Posts

        Lists posts from the accounts in a public X (Twitter) List with cursor pagination. Use it to follow a curated set of accounts.

        Args:
            list_id: Numeric ID of the public X List.
            limit: Requested number of entries. The actual number can vary.
            cursor: Value from the bottom cursor in the previous response for the next page.
        """
        return self._get(
            "/api/twitter/get-list-posts/v1",
            {
                "listId": list_id,
                "limit": limit,
                "cursor": cursor,
            },
        )
