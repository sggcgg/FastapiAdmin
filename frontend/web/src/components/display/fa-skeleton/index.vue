<template>
  <ElSkeleton v-bind="$attrs">
    <template v-for="(_, name) in $slots" :key="name" #[name]="slotProps">
      <slot :name="name" v-bind="slotProps" />
    </template>
  </ElSkeleton>
</template>

<script setup lang="ts">
// 提供页面或组件加载中的骨架占位。

import { ElSkeleton } from "element-plus";

defineOptions({ name: "FaSkeleton", inheritAttrs: false });
</script>
