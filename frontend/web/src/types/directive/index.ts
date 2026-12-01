// 声明或汇出自定义指令相关类型与取值约定，供调用方和编译器使用。

import type { Directive } from "vue";
import type { HighlightDirective, RippleDirective } from "@/directives";

declare module "vue" {
  export interface GlobalDirectives {
    vHasPerm: Directive;
    vRipple: RippleDirective;
    vHighlight: HighlightDirective;
  }
}
