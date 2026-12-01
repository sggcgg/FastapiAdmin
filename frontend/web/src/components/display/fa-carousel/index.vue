<template>
  <ElCarousel v-bind="$attrs">
    <slot />
  </ElCarousel>
</template>

<script setup lang="ts">
// 轮播多条视觉内容，并控制当前展示项。

import { ElCarousel } from "element-plus";

defineOptions({ name: "FaCarousel", inheritAttrs: false });
</script>
