const assert = require("node:assert/strict");
const test = require("node:test");

const {
  buildFullChatResponse,
  buildFullChatResponseWithTools,
  buildFullCompletionResponse,
} = require("../src/helpers/format");

test("non-streaming responses omit unavailable token usage", () => {
  const responses = [
    buildFullChatResponse("hello", "auto", "stop", "chatcmpl-test"),
    buildFullChatResponseWithTools(
      [
        {
          id: "call_test",
          type: "function",
          function: { name: "lookup", arguments: "{}" },
        },
      ],
      null,
      "auto",
      "tool_calls",
      "chatcmpl-test",
    ),
    buildFullCompletionResponse("hello", "auto", "stop", "cmpl-test"),
  ];

  for (const response of responses) {
    assert.equal(Object.hasOwn(response, "usage"), false);
    assert.equal(JSON.stringify(response).includes('"usage"'), false);
  }
});
