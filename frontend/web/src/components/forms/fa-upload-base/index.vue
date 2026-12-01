<template>
  <ElUpload ref="elUploadRef" v-bind="$attrs">
    <template v-for="(_, name) in $slots" :key="name" #[name]="slotProps">
      <slot :name="name" v-bind="slotProps" />
    </template>
  </ElUpload>
</template>

<script setup lang="ts">
// 封装页面上传控件共用的基础行为，供业务上传组件复用。

import { ref } from "vue";
import { ElUpload } from "element-plus";

defineOptions({ name: "FaUploadBase", inheritAttrs: false });

const elUploadRef = ref<InstanceType<typeof ElUpload>>();

defineExpose({ elUploadRef });
</script>
