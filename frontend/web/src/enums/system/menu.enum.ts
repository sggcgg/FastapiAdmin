// 声明或汇出菜单分类相关类型与取值约定，供调用方和编译器使用。

// 核心枚举定义
export enum MenuTypeEnum {
  CATALOG = 1, // 目录
  MENU = 2, // 菜单
  BUTTON = 3, // 按钮
  EXTLINK = 4, // 外链
}

/** 菜单可见范围（与后端 menu.scope 一致） */
export enum MenuClientEnum {
  PC = "web",
  APP = "app",
}
