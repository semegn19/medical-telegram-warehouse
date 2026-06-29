from pydantic import BaseModel


class TopProduct(BaseModel):
    product: str
    mentions: int


class ChannelActivity(BaseModel):
    channel_name: str
    total_posts: int
    avg_views: float
    avg_forwards: float


class MessageResult(BaseModel):
    message_id: int
    channel_name: str
    message_date: str
    message_text: str
    views: int | None
    forwards: int | None


class VisualContentStats(BaseModel):
    channel_name: str
    total_messages: int
    images: int
    image_percentage: float