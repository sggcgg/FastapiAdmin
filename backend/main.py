"""FastapiAdmin 后端命令行入口。

建议按下面的顺序读。直接从 backend/main.py 开始，每一步都能在仓库里找到对应入口。

1. 命令分发：看文件末尾的 fastapiadmin_cli()，再回到下面三个命令。
   在 backend 目录运行 uv run main.py run --env=dev 时，Typer 把 run 分发给 run()。
   revision 生成迁移脚本，upgrade 应用迁移，两者都不会启动 HTTP 服务。
2. 应用组装：在 run() 找到 app="app:create_app"，跳到 app/__init__.py 的 create_app()。
   先读 register_routers() 和 app/api/v1/routers.py，理解系统、监控和任务接口怎样挂进应用。
3. 启动初始化：继续读 app/__init__.py 的 lifespan()，尤其是 yield 之前。
   再点进 app/scripts/initialize.py 的 InitializeData.init_db()。例如首次启动时，先准备表结构，
   再从 backend/sql/ 导入菜单、角色和字典等种子数据，之后才连接并预热 Redis。
4. 跟一条请求：服务起来后，先打开 /api/v1/docs，或者访问 /api/v1/monitor/health/check。
   从 app/modules/monitor/health/controller.py 的 health_check() 跟到同目录的 HealthService.collect()，
   看它怎样探测数据库与 Redis、封装结果。默认端口在 app/config/setting.py 的 SERVER_PORT。
5. 再跟一条业务请求：例如字典类型列表，从 app/modules/system/dict/controller.py 的
   get_type_list_controller() 进入，再读 service.py 的分页方法和 app/core/base_crud.py 的 page()。
   这条链会经过鉴权、查询参数、数据范围、分页以及响应封装。

如果你从浏览器页面反查，先看开发者工具 Network 里的 URL。例如字典类型列表可从
frontend/web/src/api/module_system/dict.ts 找到请求，再沿后端路由总表和 controller 定位。
本地 Web 的 Vue 启动入口是 frontend/web/src/main.ts。

用断点学习时，可先在 create_app()、lifespan() 的 yield 前和 health_check() 各放一处。
前两处分别对应应用组装、启动初始化，访问健康检查地址才会命中第三处。
如果改过源码后断点再次命中，先确认是不是 DEBUG 热重载启动了新进程。
启动日志可对照 backend/logs/fastapiadmin.log 和 lifespan() 中的阶段提示。
"""

import os
from typing import Annotated

import typer
import uvicorn
from alembic import command
from alembic.config import Config
from typer.main import Typer

# Python 导入子模块时会先初始化 app 包。这里可能间接加载 app/config/setting.py，
# settings 会在首次加载时缓存。追查环境配置时，先看进程启动时的 ENVIRONMENT。
from app.common.enums import EnvironmentEnum

# 装饰器把下方函数注册为子命令，等到文件末尾调用 CLI 时才根据命令行参数执行。
fastapiadmin_cli: Typer = typer.Typer()
# 相对路径从当前工作目录解释，所以项目文档里的 CLI 示例在 backend 目录运行。
alembic_cfg: Config = Config(file_="alembic.ini")


@fastapiadmin_cli.command(
    name="run",
    help="启动 FastapiAdmin 服务, 运行 python(或uv run) main.py run --env=dev 不加参数默认 dev 环境",
)
def run(
    env: Annotated[EnvironmentEnum, typer.Option("--env", help="运行环境 (dev, prod)")] = EnvironmentEnum.DEV,
) -> None:
    """读取服务启动参数，交由 Uvicorn 加载应用工厂并处理请求。

    Args:
        env: 命令行的运行环境选项，省略时为 dev。

    Uvicorn 会调用 create_app() 拿到 FastAPI 对象，再运行 lifespan() 的启动部分。
    例如看到终端等待启动完成时，可到 lifespan() 对照最近一条初始化日志。
    """
    # 记录 CLI 选择，后续尚未加载配置的进程可读取它。当前进程若已导入 settings，
    # 这里修改环境变量不会重建已缓存的对象。
    os.environ["ENVIRONMENT"] = env.value

    from app.utils.banner import worship
    typer.secho(message=f"{worship()}", fg=typer.colors.GREEN)
    from app.config.setting import settings

    # 应用用导入字符串交给 Uvicorn，reload 或多 worker 启动子进程时可重新调用工厂。
    # 这里传入的是工厂位置。例如 "app:create_app" 中，app 指向 app/__init__.py，
    # 冒号后是函数名，factory=True 告诉 Uvicorn 调用它取得 ASGI 应用。
    uvicorn.run(
        app="app:create_app",
        factory=True,
        host=settings.SERVER_HOST,
        port=settings.SERVER_PORT,
        # DEBUG 为真时启用热重载。开发时改动源码，Uvicorn 可重新启动服务进程并再次组装应用。
        reload=settings.DEBUG,
        workers=settings.WORKERS,
        log_config=None,
        timeout_graceful_shutdown=5,
    )


@fastapiadmin_cli.command(
    name="revision",
    help="生成新的 Alembic 迁移脚本, 运行 python(或uv run) main.py revision --env=dev",
)
def revision(
    env: Annotated[EnvironmentEnum, typer.Option("--env", help="运行环境 (dev, prod)")] = EnvironmentEnum.DEV,
    message: Annotated[str, typer.Option("--message", "-m", help="迁移说明（进入迁移文件名 slug）")] = "迁移脚本",
) -> None:
    """对比配置指向的数据库与 ORM 模型，生成候选迁移脚本。

    Args:
        env: 命令行指定的环境，配置何时读取见文件顶部的导入说明。
        message: 迁移说明，会出现在脚本描述和文件名中。

    例如模型新增一列后，可以从 app/alembic/versions/ 查看生成的升级与回滚操作。
    脚本是否落盘由 app/alembic/env.py 的生成钩子决定。
    """
    os.environ["ENVIRONMENT"] = env.value
    command.revision(config=alembic_cfg, autogenerate=True, message=message)
    typer.echo(message="迁移脚本已生成")


@fastapiadmin_cli.command(
    name="upgrade",
    help="应用最新的 Alembic 迁移, 运行 python(或uv run) main.py upgrade --env=dev",
)
def upgrade(
    env: Annotated[EnvironmentEnum, typer.Option("--env", help="运行环境 (dev, prod)")] = EnvironmentEnum.DEV,
) -> None:
    """执行尚未应用的迁移，直到当前迁移链的 head。

    Args:
        env: 命令行指定的环境，配置何时读取见文件顶部的导入说明。

    例如库还停在上一版本时，Alembic 会依次运行缺少的升级步骤。
    读 app/alembic/env.py 可看到迁移怎样拿到连接和 ORM metadata。
    """
    os.environ["ENVIRONMENT"] = env.value
    command.upgrade(config=alembic_cfg, revision="head")
    typer.echo(message="所有迁移已应用。")


if __name__ == "__main__":
    # 直接运行本文件时才进入命令行解析。比如导入该模块查看函数时，不会执行 run 或 upgrade。
    fastapiadmin_cli()
