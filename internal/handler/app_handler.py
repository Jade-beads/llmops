import os

from flask import request, jsonify
from openai import OpenAI

from internal.schema.app_schema import CompletionReq
from pkg.response import Response, HttpCode


class AppHandler:
    """Chat endpoints."""

    def completion(self):
        payload = request.get_json(silent=True) or {}
        query = payload.get("query")
        req = CompletionReq()
        if not req.validate():
            return req.errors

        api_key = os.getenv("OPENAI_API_KEY")
        if not api_key:
            return {"error": "OPENAI_API_KEY is not configured."}, 500

        client = OpenAI(api_key=api_key)
        completion = client.chat.completions.create(
            model="gpt-5.4-nano",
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
        resp = Response(code=HttpCode.SUCCESS, message="", data={"content": content})
        return jsonify(resp), 200

    def ping(self):
        return {"ping": "pong"}
