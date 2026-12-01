// 接入代码编辑器依赖和语言支持，供代码预览或文本编辑组件使用。

import type { App } from "vue";
import { InstallCodeMirror } from "codemirror-editor-vue3";

export function initCodeMirror(app: App<Element>): void {
  app.use(InstallCodeMirror);
}
