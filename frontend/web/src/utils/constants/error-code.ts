// 维护错误码到可读提示的映射，供请求与下载错误处理使用。

/** Error code map (flattened). */

const errorCode: Record<string, string> = {
  "401": "认证失败，无法访问系统资源",
  "403": "当前操作没有权限",
  "404": "访问资源不存在",
  default: "系统未知错误，请反馈给管理员",
};

export default errorCode;
