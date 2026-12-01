<template>
  <div />
</template>

<script setup lang="ts">
// 承载刷新或跳转流程的中转路由，将页面导航交还给解析后的目标地址。

import { useRoute, useRouter } from "vue-router";

const route = useRoute();
const router = useRouter();

const { params, query } = route;
const { path } = params;

router.replace({ path: "/" + path, query });
</script>
