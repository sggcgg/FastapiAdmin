// 声明或汇出生成的 uni-app 路由模块相关类型与取值约定，供调用方和编译器使用。

declare module 'virtual:uni-pages' {
  interface Page {
    path: string
    style?: Record<string, any>
    [key: string]: any
  }

  interface SubPackage {
    root: string
    pages: Page[]
    [key: string]: any
  }

  export const pages: Page[]
  export const subPackages: SubPackage[]
}
