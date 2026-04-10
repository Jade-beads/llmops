from flask import Flask

from config import Config
from internal.exception import CustomException
from internal.router import Router
from pkg.response import json, Response, HttpCode


class Http(Flask):
    """Http服务引擎"""

    def __init__(self, *args, conf: Config, router: Router, **kwargs):
        super().__init__(*args, **kwargs)
        self.config.from_object(conf)
        self.register_error_handler(Exception, self._register_error_handler)
        #  注册应用路由
        router.register_router(self)

    def _register_error_handler(self, error: Exception):
        print("异常", error)
        # 如果异常是手动抛出的异常
        if isinstance(error, CustomException):
            return json(Response(code=error.code, message=error.message, data=error.data))
        if self.debug:
            raise error
        # 如果异常不是手动抛出 而是程序内部异常
        else:
            return json(Response(code=HttpCode.FAIL, message=str(error), data={}))
