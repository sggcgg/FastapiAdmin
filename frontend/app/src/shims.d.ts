// 声明或汇出项目编译相关类型与取值约定，供调用方和编译器使用。

export {}

declare module 'vue' {
  type Hooks = App.AppInstance & Page.PageInstance
  interface ComponentCustomOptions extends Hooks {}
}
