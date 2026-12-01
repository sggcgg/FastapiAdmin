// 声明或汇出富文本组件模块相关类型与取值约定，供调用方和编译器使用。

declare module "@wangeditor-next/editor-for-vue" {
  import type { DefineComponent } from "vue";

  export const Editor: DefineComponent<Record<string, unknown>, any, any>;
  export const Toolbar: DefineComponent<Record<string, unknown>, any, any>;
}
