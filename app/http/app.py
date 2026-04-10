from dotenv import load_dotenv
from injector import Injector

from config import Config
from internal.router import Router
from internal.server import Http

# 将环境变量加载到全局
load_dotenv()
conf = Config()
injector = Injector()

app = Http(__name__, conf=conf, router=injector.get(Router))
if __name__ == "__name__":
    app.run(debug=True)
