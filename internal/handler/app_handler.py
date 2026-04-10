import os

from flask import request
from openai import OpenAI

from internal.exception import CustomException
from internal.schema.app_schema import CompletionReq
from pkg.response import success_json, fail_json, validate_error_json


class AppHandler:
    """Chat endpoints."""

    def completion(self):
        payload = request.get_json(silent=True) or {}
        query = payload.get("query")
        req = CompletionReq()
        if not req.validate():
            return validate_error_json(req.errors)
            # return req.errors

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return fail_json({"content": "OPENAI_API_KEY is not configured."})
            # return {"error": "OPENAI_API_KEY is not configured."}, 500

        client = OpenAI(api_key=api_key)
        completion = client.chat.completions.create(
            model="gpt-4",
            messages=[
                {
                    "role": "system",
                    "content": "你是 OpenAI 开发的助手，请根据用户输入回复对应信息。",
                },
                {
                    "role": "user",
                    "content": query,
                },
            ],
        )

        content = completion.choices[0].message.content
        # resp = Response(code=HttpCode.SUCCESS, message="", data=)
        return success_json({"content": content})

    def ping(self):
        raise CustomException("响应异常")
    # return {"ping": "pong"}
