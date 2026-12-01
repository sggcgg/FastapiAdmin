// 声明或汇出用户登录相关类型与取值约定，供调用方和编译器使用。

export type AccountKey = "super" | "admin" | "user";

export interface Account {
  key: AccountKey;
  label: string;
  username: string;
  password: string;
  roles: string[];
}
