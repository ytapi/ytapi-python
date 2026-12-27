"""Response shapes documented at https://docs.ytapi.dev.

Fields are optional in the type because pages after the first omit some of
them (a playlist page after the first carries videos only). The client
returns the JSON object as decoded; it does not drop unknown keys.
"""

from __future__ import annotations

from typing import Any, Literal, TypedDict

TranscriptFormat = Literal[
    "segments",
    "word_timestamps",
    "sentences",
    "markdown",
    "text",
    "srt",
    "vtt",
    "json3",
]
TrackPolicy = Literal["manual_first", "asr_first", "exact_only"]
SearchType = Literal["video", "channel", "playlist", "shorts", "movie"]
SortBy = Literal["newest", "popular", "oldest"]
CommentSort = Literal["top", "newest"]
UploadDate = Literal["hour", "today", "week", "month", "year"]
DurationFilter = Literal["short", "medium", "long"]
SearchSort = Literal["relevance", "rating", "upload_date", "view_count"]
BatchTaskType = Literal["transcript", "basic_info"]
BatchStatus = Literal["pending", "processing", "completed", "failed"]
TranscriptionFormat = Literal[
    "segments",
    "word_timestamps",
    "words",
    "sentences",
    "markdown",
    "text",
    "srt",
    "vtt",
    "json3",
]
TranscriptionMode = Literal["auto", "native", "generate"]
TranscriptionPlatform = Literal["youtube", "tiktok", "instagram", "twitter", "facebook"]
TranscriptionStatus = Literal["queued", "running", "succeeded", "failed"]

JSON_FORMATS = frozenset({"segments", "word_timestamps", "sentences", "json3"})
TEXT_FORMATS = frozenset({"markdown", "text", "srt", "vtt"})


class Thumbnail(TypedDict, total=False):
    url: str
    width: int
    height: int


class Word(TypedDict, total=False):
    word: str
    start: float
    end: float


class Segment(TypedDict, total=False):
    text: str
    start: float
    end: float
    duration: float
    words: list[Word]


class Transcript(TypedDict, total=False):
    video_id: str
    language: str
    track_kind: Literal["manual", "asr"]
    duration_seconds: float
    has_word_level: bool
    segments: list[Segment]


class CaptionLanguage(TypedDict, total=False):
    code: str
    name: str
    kind: str


class BasicChannel(TypedDict, total=False):
    id: str
    title: str
    url: str


class VideoBasicInfo(TypedDict, total=False):
    video_id: str
    title: str
    length_seconds: float
    channel: BasicChannel
    available_languages: list[CaptionLanguage]


class VideoChannel(TypedDict, total=False):
    id: str
    title: str
    url: str
    subscribers: str
    subscriber_count: int  # ``subscribers`` as an approximate number
    is_verified: bool
    avatar_url: str


class Chapter(TypedDict, total=False):
    title: str
    start_time_seconds: float
    time_description: str


class DescriptionLink(TypedDict, total=False):
    text: str
    url: str


class MusicTrack(TypedDict, total=False):
    title: str
    artist: str
    album: str


class RelatedVideo(TypedDict, total=False):
    video_id: str
    title: str
    channel_title: str
    channel_id: str
    length_text: str
    view_count_text: str
    published_text: str


class VideoInfo(TypedDict, total=False):
    video_id: str
    title: str
    description: str
    length_seconds: float
    view_count: int
    like_count: int
    comment_count: int  # rounded by YouTube; absent when comments are off
    comment_count_text: str
    published: int
    keywords: list[str]
    is_live: bool
    is_upcoming: bool  # a scheduled live stream or premiere
    is_live_content: bool
    scheduled_start: int  # Unix start time, upcoming only
    channel: VideoChannel
    thumbnails: list[Thumbnail]
    available_languages: list[CaptionLanguage]
    chapters: list[Chapter]
    ai_summary: str  # YouTube's own summary, when it shows one
    content_disclosure: str  # YouTube's "How this was made" note
    hashtags: list[str]
    links: list[DescriptionLink]
    music: list[MusicTrack]
    related: list[RelatedVideo]  # up to 20


class HeatmapPeak(TypedDict, total=False):
    start_seconds: float
    end_seconds: float
    intensity: float  # 0 to 1, relative to the video's own peak
    label: str  # "Most replayed" on YouTube's own marker


class HeatmapPoint(TypedDict, total=False):
    start_seconds: float
    end_seconds: float
    intensity: float


class Heatmap(TypedDict, total=False):
    """YouTube's "most replayed" graph, condensed to 20 parts."""

    video_id: str
    length_seconds: int
    most_replayed: HeatmapPeak
    peaks: list[HeatmapPeak]  # up to 5, in time order
    curve: list[HeatmapPoint]


class CommentAuthor(TypedDict, total=False):
    name: str
    channel_id: str
    avatar_url: str
    is_channel_owner: bool
    is_verified: bool
    is_artist: bool


class Comment(TypedDict, total=False):
    id: str
    text: str
    author: CommentAuthor
    like_count: int  # YouTube's rounded figure: "12K" is 12000
    like_count_text: str
    reply_count: int
    published_text: str  # relative, such as "3 years ago"
    is_edited: bool
    is_pinned: bool
    is_hearted: bool
    replies_cursor: str  # pass to get_comment_replies; only when it has replies


class CommentsPage(TypedDict, total=False):
    video_id: str
    sort: CommentSort  # absent on pages of replies
    comment_count: int  # the video's total, first page only; rounded by YouTube
    comment_count_text: str
    comments: list[Comment]
    has_more: bool
    next_cursor: str | None


class PlaylistVideo(TypedDict, total=False):
    video_id: str
    title: str
    index: int
    length_seconds: float
    length_text: str
    author: str


class PlaylistPage(TypedDict, total=False):
    playlist_id: str
    title: str
    video_count: int
    view_count_text: str
    author: str
    thumbnails: list[Thumbnail]
    videos: list[PlaylistVideo]
    has_more: bool
    next_cursor: str | None


class Channel(TypedDict, total=False):
    channel_id: str
    title: str
    handle: str
    description: str
    subscriber_count: int
    subscriber_count_text: str
    custom_url: str
    country: str
    video_count: int
    verified: bool
    thumbnails: list[Thumbnail]
    banners: list[Thumbnail]
    links: list[str]
    available_tabs: list[str]


class ChannelVideo(TypedDict, total=False):
    video_id: str
    title: str
    length_text: str
    view_count_text: str
    published_text: str
    thumbnails: list[Thumbnail]


class ChannelLatest(TypedDict, total=False):
    channel_id: str
    channel_title: str
    latest_video: ChannelVideo
    recent_videos: list[ChannelVideo]


class ChannelVideosPage(TypedDict, total=False):
    channel_id: str
    channel_title: str
    has_more: bool
    next_cursor: str | None
    continuation: str | None
    videos: list[ChannelVideo]


class ChannelPlaylist(TypedDict, total=False):
    playlist_id: str
    title: str
    video_count: int
    video_count_text: str
    thumbnails: list[Thumbnail]


class ChannelPlaylistsPage(TypedDict, total=False):
    playlists: list[ChannelPlaylist]
    has_more: bool
    next_cursor: str | None


class SearchItem(TypedDict, total=False):
    id: str
    type: str
    title: str
    description: str
    author: str
    channel_id: str
    length_seconds: float
    length_text: str
    view_count_text: str
    published_text: str
    thumbnails: list[Thumbnail]
    handle: str
    subscriber_count_text: str
    video_count_text: str
    badges: list[str]


class SearchPage(TypedDict, total=False):
    query: str
    type: str
    has_more: bool
    next_cursor: str | None
    items: list[SearchItem]


class Suggestions(TypedDict, total=False):
    query: str
    suggestions: list[str]


class BalanceDailyQuota(TypedDict, total=False):
    limit: int
    remaining: int
    resets_in_seconds: int


class BalanceAITranscription(TypedDict, total=False):
    minutes_total: int
    minutes_used: int
    minutes_remaining: int


class BalanceResponse(TypedDict, total=False):
    tier: str
    credit_balance: int | None
    daily_quota: BalanceDailyQuota | None
    ai_transcription: BalanceAITranscription


class TranscriptionSubmit(TypedDict, total=False):
    id: str
    status: str
    duration_seconds: int
    estimated_credits: int
    poll_url: str
    platform: str
    mode: str
    video_id: str
    title: str
    has_thumbnail: bool


class TranscriptionError(TypedDict, total=False):
    code: str
    message: str
    retryable: bool


class TranscriptionResult(TypedDict, total=False):
    source: str
    track_kind: str
    language: str
    billed_minutes: int
    no_speech: bool
    content: str
    segments: list[Segment]
    events: list[dict[str, Any]]


class TranscriptionJob(TypedDict, total=False):
    id: str
    status: str
    video_id: str
    credits_charged: int
    platform: str
    mode: str
    title: str
    has_thumbnail: bool
    duration_seconds: int
    error: TranscriptionError | None
    result: TranscriptionResult | None


class TranscriptionAllowance(TypedDict, total=False):
    unlimited: bool
    allowance_minutes_remaining: int | None
    allowance_minutes_total: int | None
    balance_credits: int
    credits_per_minute: int


class BatchTask(TypedDict, total=False):
    id: str
    type: BatchTaskType
    video_id: str
    format: TranscriptFormat
    languages: list[str]
    track_policy: TrackPolicy
    word_level: bool


class BatchSubmit(TypedDict, total=False):
    id: str
    status: str
    total: int
    estimated_credits: int
    created_at: str


class BatchTaskError(TypedDict, total=False):
    code: str
    message: str


class BatchTaskResult(TypedDict, total=False):
    id: str
    type: str
    video_id: str
    status: int
    data: Any
    error: BatchTaskError


class BatchJob(TypedDict, total=False):
    id: str
    status: str
    total: int
    successful: int
    failed: int
    credits_deducted: int
    duration_ms: int
    results: list[BatchTaskResult]
    created_at: str
    completed_at: str | None
