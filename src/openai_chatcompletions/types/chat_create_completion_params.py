# File generated from our OpenAPI spec by Stainless. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union, Iterable, Optional
from typing_extensions import Literal, Required, TypeAlias, TypedDict

from .chat_completion_message_tool_call_param import ChatCompletionMessageToolCallParam

__all__ = [
    "ChatCreateCompletionParams",
    "Message",
    "MessageSystem",
    "MessageUser",
    "MessageUserContentUnionMember1",
    "MessageUserContentUnionMember1Text",
    "MessageUserContentUnionMember1ImageURL",
    "MessageUserContentUnionMember1ImageURLImageURL",
    "MessageAssistant",
    "MessageTool",
    "ResponseFormat",
    "ResponseFormatResponseFormatText",
    "ResponseFormatResponseFormatJsonObject",
    "ResponseFormatResponseFormatJsonSchema",
    "ResponseFormatResponseFormatJsonSchemaJsonSchema",
    "Tool",
    "ToolFunction",
]


class ChatCreateCompletionParams(TypedDict, total=False):
    messages: Required[Iterable[Message]]
    """A list of messages comprising the conversation so far."""

    model: Required[str]
    """ID of the model to use (e.g., gpt-4o, gpt-4o-mini, o3)."""

    logprobs: Optional[bool]
    """Whether to return log probabilities of the output tokens."""

    max_tokens: Optional[int]
    """Maximum tokens to generate. Deprecated in favor of max_completion_tokens."""

    presence_penalty: Optional[float]
    """Penalize new tokens based on whether they appear in the text so far."""

    response_format: ResponseFormat
    """The format that the model must output."""

    seed: Optional[int]
    """For deterministic sampling (beta)."""

    stream: Optional[bool]
    """If true, partial message deltas will be sent as server-sent events."""

    temperature: Optional[float]
    """Sampling temperature between 0 and 2."""

    tools: Iterable[Tool]
    """A list of tools the model may call."""

    top_p: Optional[float]
    """Nucleus sampling probability mass."""


class MessageSystem(TypedDict, total=False):
    content: Required[str]
    """The contents of the system message."""

    role: Required[Literal["system"]]

    name: str
    """Optional name for the participant."""


class MessageUserContentUnionMember1Text(TypedDict, total=False):
    text: Required[str]
    """The text content."""

    type: Required[Literal["text"]]


class MessageUserContentUnionMember1ImageURLImageURL(TypedDict, total=False):
    url: Required[str]
    """URL of the image or base64 encoded image data."""

    detail: Literal["auto", "low", "high"]


class MessageUserContentUnionMember1ImageURL(TypedDict, total=False):
    image_url: Required[MessageUserContentUnionMember1ImageURLImageURL]

    type: Required[Literal["image_url"]]


MessageUserContentUnionMember1: TypeAlias = Union[
    MessageUserContentUnionMember1Text, MessageUserContentUnionMember1ImageURL
]


class MessageUser(TypedDict, total=False):
    content: Required[Union[str, Iterable[MessageUserContentUnionMember1]]]
    """The contents of the user message."""

    role: Required[Literal["user"]]

    name: str
    """Optional name for the participant."""


class MessageAssistant(TypedDict, total=False):
    role: Required[Literal["assistant"]]

    content: Optional[str]
    """The contents of the assistant message."""

    name: str
    """Optional name for the participant."""

    tool_calls: Iterable[ChatCompletionMessageToolCallParam]


class MessageTool(TypedDict, total=False):
    content: Required[str]
    """The contents of the tool message."""

    role: Required[Literal["tool"]]

    tool_call_id: Required[str]
    """Tool call that this message is responding to."""


Message: TypeAlias = Union[MessageSystem, MessageUser, MessageAssistant, MessageTool]


class ResponseFormatResponseFormatText(TypedDict, total=False):
    type: Required[Literal["text"]]


class ResponseFormatResponseFormatJsonObject(TypedDict, total=False):
    type: Required[Literal["json_object"]]


class ResponseFormatResponseFormatJsonSchemaJsonSchema(TypedDict, total=False):
    name: Required[str]
    """The name of the response format."""

    description: str

    schema: object
    """The JSON schema for the response."""

    strict: bool


class ResponseFormatResponseFormatJsonSchema(TypedDict, total=False):
    json_schema: Required[ResponseFormatResponseFormatJsonSchemaJsonSchema]

    type: Required[Literal["json_schema"]]


ResponseFormat: TypeAlias = Union[
    ResponseFormatResponseFormatText, ResponseFormatResponseFormatJsonObject, ResponseFormatResponseFormatJsonSchema
]


class ToolFunction(TypedDict, total=False):
    name: Required[str]
    """The name of the function to be called."""

    description: str
    """A description of what the function does."""

    parameters: object
    """The parameters the function accepts, described as a JSON Schema object."""

    strict: bool
    """Whether to enable strict schema adherence."""


class Tool(TypedDict, total=False):
    function: Required[ToolFunction]

    type: Required[Literal["function"]]
