# 以 backend 的位置推导日志、种子数据、迁移和模板目录，供启动、迁移及代码生成流程复用。

from pathlib import Path

# 后端根目录 backend/，用文件位置定位。例如从不同目录启动，种子数据仍读 backend/sql/。
BASE_DIR = Path(__file__).parent.parent.parent

# alembic 迁移文件存放路径
ALEMBIC_VERSION_DIR = BASE_DIR / "app" / "alembic" / "versions"

# 日志文件路径
LOG_DIR = BASE_DIR / "logs"

# 静态资源目录
STATIC_DIR = BASE_DIR / "static"

# 环境配置目录
ENV_DIR = BASE_DIR / "env"

# 初始化脚本
SCRIPT_DIR: Path = BASE_DIR / "sql"

# 模版文件配置（统一管理代码生成模板 + HTML 模板）
TEMPLATE_DIR: Path = BASE_DIR / "templates"

# 后端内置静态托管使用的构建目录。开发时由 Vite 提供页面，可独立于此目录。
FRONTEND_DIST_DIR: Path = BASE_DIR / "dist"

# banner.txt 文件路径
BANNER_FILE = BASE_DIR / "banner.txt"

# IP 归属地离线库（ip2region xdb）
IP2REGION_DIR = BASE_DIR / "data" / "ip2region"
IP2REGION_XDB_V4 = IP2REGION_DIR / "ip2region_v4.xdb"
