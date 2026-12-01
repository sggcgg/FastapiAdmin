/// <reference types="vitepress/client" />
// 声明或汇出构建环境变量相关类型与取值约定，供调用方和编译器使用。


declare module '*.vue' {
  import type { DefineComponent } from 'vue'

  const component: DefineComponent<Record<string, never>, Record<string, never>, any>
  export default component
}
