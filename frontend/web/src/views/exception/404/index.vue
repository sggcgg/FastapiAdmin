<!-- 404页面 -->
<template>
  <FaException
    :data="{
      title: '404',
      desc: $t('exceptionPage.404'),
      btnText: $t('exceptionPage.gohome'),
      imgUrl,
    }"
  />
</template>

<script setup lang="ts">
// 路由切换到 404 时显示页面不存在提示及可用的导航操作。

import imgUrl from "@imgs/svg/404.svg";
defineOptions({ name: "Exception404" });
</script>
