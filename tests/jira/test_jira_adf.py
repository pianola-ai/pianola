import pytest

from adf import from_markdown, to_text


def text(value, *marks):
    node = {"type": "text", "text": value}
    if marks:
        node["marks"] = list(marks)
    return node


def link(href):
    return {"type": "link", "attrs": {"href": href}}


def paragraph(*content):
    return {"type": "paragraph", "content": list(content)}


def blocks(markdown):
    return from_markdown(markdown)["content"]


def test_a_document_of_version_1():
    assert from_markdown("a")["type"] == "doc" and from_markdown("a")["version"] == 1


def test_lines_of_a_paragraph_stay_lines():
    assert blocks("Roma\nMilano") == [paragraph(text("Roma"), {"type": "hardBreak"}, text("Milano"))]


def test_blank_lines_separate_paragraphs():
    assert blocks("one\n\n\ntwo") == [paragraph(text("one")), paragraph(text("two"))]


@pytest.mark.parametrize("markdown, expected", [
    ("**bold**", [text("bold", {"type": "strong"})]),
    ("*italic*", [text("italic", {"type": "em"})]),
    ("`a * b`", [text("a * b", {"type": "code"})]),
    ("see [PR #3](https://x.io/pull/3)", [text("see "), text("PR #3", link("https://x.io/pull/3"))]),
    ("at https://x.io/a.", [text("at "), text("https://x.io/a", link("https://x.io/a")), text(".")]),
    ("**[Developer] PR in review:** [PR](https://x.io)",
     [text("[Developer] PR in review:", {"type": "strong"}), text(" "), text("PR", link("https://x.io"))]),
    ("2 * 3 * 4", [text("2 * 3 * 4")]),
    ("snake_case_name", [text("snake_case_name")]),
])
def test_inline_marks(markdown, expected):
    assert blocks(markdown) == [paragraph(*expected)]


def test_lists():
    assert blocks("- a\n- b\n\n1. c") == [
        {"type": "bulletList", "content": [{"type": "listItem", "content": [paragraph(text("a"))]},
                                           {"type": "listItem", "content": [paragraph(text("b"))]}]},
        {"type": "orderedList", "content": [{"type": "listItem", "content": [paragraph(text("c"))]}]},
    ]


def test_a_list_right_after_a_paragraph():
    assert [block["type"] for block in blocks("Steps:\n1. open\n2. check")] == ["paragraph", "orderedList"]


def test_a_code_block_keeps_its_text():
    assert blocks("```python\nx = **1**\n\ny = 2\n```") == [
        {"type": "codeBlock", "attrs": {"language": "python"}, "content": [text("x = **1**\n\ny = 2")]}]


def test_reading_keeps_lines_and_addresses():
    document = {"type": "doc", "content": [
        paragraph(text("Roma"), {"type": "hardBreak"}, text("Milano")),
        paragraph(text("PR #3", link("https://x.io/3")), text(" "), text("https://x.io/4", link("https://x.io/4"))),
    ]}
    assert to_text(document) == "Roma\nMilano\n\nPR #3 (https://x.io/3) https://x.io/4"


def test_reading_a_newline_inside_a_text_node():
    assert to_text({"type": "doc", "content": [paragraph(text("a\n\nb"))]}) == "a\n\nb"


def test_reading_lists_headings_code_and_tables():
    document = {"type": "doc", "content": [
        {"type": "heading", "attrs": {"level": 2}, "content": [text("Steps")]},
        {"type": "orderedList", "content": [{"type": "listItem", "content": [paragraph(text("open"))]}]},
        {"type": "codeBlock", "attrs": {"language": "sh"}, "content": [text("ls")]},
        {"type": "table", "content": [{"type": "tableRow", "content": [
            {"type": "tableHeader", "content": [paragraph(text("a"))]},
            {"type": "tableCell", "content": [paragraph(text("b"))]}]}]},
    ]}
    assert to_text(document) == "## Steps\n\n1. open\n\n```sh\nls\n```\n\n| a | b |"


def test_unknown_nodes_let_their_text_through():
    document = {"type": "doc", "content": [{"type": "somethingNew", "content": [
        paragraph(text("kept"), {"type": "mention", "attrs": {"text": "@Ann"}})]}]}
    assert to_text(document) == "kept@Ann"


def test_a_round_trip_keeps_the_text():
    markdown = "**[Developer] To test:** PIASBX-6\n\nSteps:\n1. open docs/citta.txt\n2. check https://x.io/pull/3"
    assert to_text(from_markdown(markdown)) == (
        "[Developer] To test: PIASBX-6\n\nSteps:\n\n1. open docs/citta.txt\n2. check https://x.io/pull/3")


def test_reading_nothing():
    assert to_text(None) == ""
