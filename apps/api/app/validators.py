"""공백 입력 검증: P0~P2 필수 텍스트 속성에만 적용."""

from typing import Annotated

from pydantic import AfterValidator, BeforeValidator

INVISIBLE_CHARS = frozenset({
    "\u200b",  # Zero Width Space
    "\u200c",  # Zero Width Non-Joiner
    "\u200d",  # Zero Width Joiner
    "\u2060",  # Word Joiner
    "\ufeff",  # Zero Width No-Break Space
})


def is_whitespace(ch: str) -> bool:
    return ch.isspace() or ch in INVISIBLE_CHARS


def is_blank(value: str) -> bool:
    return all(is_whitespace(ch) for ch in value)


def require_non_blank(value: str) -> str:
    if is_blank(value):
        raise ValueError("공백만 입력할 수 없습니다.")
    return value


def require_no_whitespace(value: str) -> str:
    if any(is_whitespace(ch) for ch in value):
        raise ValueError("닉네임에는 공백 문자를 사용할 수 없습니다.")
    return value


def trim_name(value):
    if not isinstance(value, str):
        return value
    start, end = 0, len(value)
    while start < end and is_whitespace(value[start]):
        start += 1
    while end > start and is_whitespace(value[end - 1]):
        end -= 1
    return value[start:end]


NonBlank = Annotated[str, AfterValidator(require_non_blank)]
NoWhitespace = Annotated[str, AfterValidator(require_no_whitespace)]
TrimmedNonBlank = Annotated[
    str, BeforeValidator(trim_name), AfterValidator(require_non_blank)
]
