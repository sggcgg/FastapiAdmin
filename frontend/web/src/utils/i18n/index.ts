// 提供独立于组件的翻译工具，供静态配置或普通工具函数读取语言文案。

import i18n from "@/locales";

export function translateRouteTitle(title: unknown): string {
  if (typeof title !== "string") return String(title);

  const key = `route.${title}`;
  if (i18n.global.te(key)) {
    const t = i18n.global.t as (key: string) => string;
    return t(key);
  }
  return title;
}
