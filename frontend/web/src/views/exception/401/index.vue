<!-- 401页面 -->
<template>
  <FaException
    :data="{
      title: '401',
      desc: $t('exceptionPage.401'),
      btnText: $t('exceptionPage.gohome'),
      imgUrl,
    }"
  />
</template>

<script setup lang="ts">
// 路由切换到 401 时显示未认证提示及可用的导航操作。

import imgUrl from "@imgs/svg/401.svg";
defineOptions({ name: "401" });
</script>
