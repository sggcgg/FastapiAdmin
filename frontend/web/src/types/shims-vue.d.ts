// 声明或汇出Vue 模块相关类型与取值约定，供调用方和编译器使用。

declare module "*.vue" {
  import type { DefineComponent } from "vue";
  const component: DefineComponent<{}, {}, any>;
  export default component;
}
