
from flask import Flask
from routes import front, back
from utils import debug
from config import BaseConfig

app = Flask(__name__)

# 加载配置
app.config.from_object(BaseConfig)
#===========================注册路由=====================================#
app.register_blueprint(front)
app.register_blueprint(back)

#==========================ROUTES调试===================================#
debug.routes_debug(current_app=app)


# print(app.config['SECRET_KEY'])
# print(app.config['SERVER_NAME'])

if __name__ == '__main__':
    app.run(
        debug=True,
    )

